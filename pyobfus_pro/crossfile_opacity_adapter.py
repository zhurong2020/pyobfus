"""Slice C of the multi-module L3 + application-key design: the Pro adapter.

This is the Pro, encryption-side counterpart to the Community planning layer in
``pyobfus.core.crossfile_opacity`` (slices A/B). It consumes an **explicit set
of final (already-renamed) target names** -- never re-matching ``opacity.toml``
on the short source or selecting by decorator name -- encrypts each target's
compiled code with the application key, and rewrites the module so each target
becomes an L3 stub that materializes lazily at first call.

Design contract honoured here (docs/CROSSFILE_OPACITY_DESIGN.md §4.4-§4.7, §5):

- The runtime key is referenced **directly** as a key expression
  ``<key> = provided_key("<ENV>")``. The raw key is used only in-process for
  build-time encryption; it never appears as a module constant, not even
  transiently as a ``_LAYER_KEY = b"..."`` literal that is later rewritten.
- Helper / cipher-constant / key / import-alias names are allocated from names
  not already used in the module, rather than reusing fixed spellings.
- The module docstring and ``__future__`` prologue stay ahead of injected code.
- Every target is round-tripped (encrypt -> decrypt -> compare) in the build
  process, and the emitted source is scanned so the key cannot leak.

The adapter only ``compile``s; it never executes the user module and never
calls the key provider.
"""

from __future__ import annotations

import ast
import base64
import marshal
import importlib.util
import sys
import sysconfig
import types
from dataclasses import dataclass, field
from typing import Iterable, List, Optional, Tuple

from pyobfus.core.scoped_bindings import definitions
from .crossfile_targets import Analysis, analyze, check_selection
from pyobfus.core.unparse import unparse
from pyobfus_runtime.opacity import _decrypt_code, _encrypt_code

_RUNTIME_MODULE = "pyobfus_runtime"
_DISPATCH_IMPORT = "_l3_dispatch"
_PROVIDED_KEY_IMPORT = "provided_key"
_KEY_SIZE = 32  # AES-256


class CrossfileOpacityAdapterError(ValueError):
    """Raised when the explicit target set cannot be encrypted safely."""


@dataclass(frozen=True)
class EncryptedTarget:
    final_name: str
    cipher_const: str


@dataclass(frozen=True)
class AdapterResult:
    source: str
    env_name: str
    key_name: str
    dispatch_alias: str
    provided_key_alias: str
    targets: Tuple[EncryptedTarget, ...] = field(default_factory=tuple)


def encrypt_targets(
    final_source: str,
    target_final_names: Iterable[str],
    *,
    key: bytes,
    env_name: str,
    filename: str = "<crossfile-opacity>",
    code_filename: Optional[str] = None,
    interpreter_guard: bool = False,
    prepared: Optional[Analysis] = None,
) -> AdapterResult:
    """Encrypt an explicit set of scoped functions in already-renamed source.

    Args:
        final_source: the module source after Core's rename pass.
        target_final_names: the final (renamed) names to encrypt -- typically
            the ``final_name`` values from the slice-B correspondence. Each must
            resolve to exactly one scoped ``def`` and no competing
            binding of that name.
        key: the 32-byte application key, used only for build-time encryption.
        env_name: the environment-variable name the runtime key expression
            reads (``provided_key("<env_name>")``).
        filename: used for ``compile`` diagnostics only.
        prepared: fully validated final module and definition records from the builder.
        code_filename: when given, each encrypted target's code object (and its
            nested code) is stamped with this ``co_filename`` before encryption,
            so a traceback from the materialized function carries a dedicated
            frame identity (slice D's ``<pyobfus-l3:...>`` identity). Defaults to
            ``filename``.

    Returns:
        An :class:`AdapterResult` with the transformed source and the names it
        allocated.

    Raises:
        CrossfileOpacityAdapterError: on an unknown/ambiguous target, a target
            with free variables, a failed round-trip, or a detected key leak.
        ValueError: when ``key`` is not 32 bytes.
    """
    from pyobfus._entitlement import require_pro_access

    require_pro_access()
    if not isinstance(key, (bytes, bytearray)) or len(key) != _KEY_SIZE:
        raise ValueError(
            f"key must be exactly {_KEY_SIZE} bytes, got "
            f"{len(key) if isinstance(key, (bytes, bytearray)) else type(key).__name__}"
        )
    if not env_name:
        raise CrossfileOpacityAdapterError("env_name must be a non-empty string")

    targets = list(dict.fromkeys(target_final_names))  # de-dup, preserve order
    if not targets:
        raise CrossfileOpacityAdapterError("no targets requested")

    try:
        analysis = prepared or analyze("<adapter>", final_source, filename)
        check_selection(analysis, targets)
    except ValueError as exc:
        raise CrossfileOpacityAdapterError(str(exc)) from exc
    if prepared is not None and set(targets) != set(analysis.records):
        raise CrossfileOpacityAdapterError("Incomplete target correspondence")
    tree = analysis.tree
    original_codes = {path: analysis.codes[path] for path in targets}
    outer = {
        path: [ast.dump(d) for d in analysis.functions[path].decorator_list] for path in targets
    }

    # Stamp the dedicated frame identity before encryption, so the running
    # (decrypted) function reports it in tracebacks (slice D).
    if code_filename is not None:
        original_codes = {
            name: _restamp_co_filename(code, code_filename) for name, code in original_codes.items()
        }

    # Allocate names that do not collide with anything the module already uses.
    used = _used_identifiers(tree)
    gen = _FreshNames(used)
    dispatch_alias = gen.fresh("_pyobfus_dispatch")
    provided_key_alias = gen.fresh("_pyobfus_provided_key")
    key_name = gen.fresh("_pyobfus_l3_key")
    cipher_names = {name: gen.fresh(f"_pyobfus_cipher_{i}") for i, name in enumerate(targets)}

    # Encrypt each target's code with the in-memory key.
    cipher_blobs = {name: _encrypt_code(code, key) for name, code in original_codes.items()}

    # Build-process round-trip: decrypt and compare before emitting anything.
    for name, blob in cipher_blobs.items():
        _verify_round_trip(name.split(".")[-1], blob, key, original_codes[name])

    transformed = _rewrite_module(
        tree,
        targets=targets,
        cipher_blobs=cipher_blobs,
        cipher_names=cipher_names,
        dispatch_alias=dispatch_alias,
        provided_key_alias=provided_key_alias,
        key_name=key_name,
        env_name=env_name,
    )
    if interpreter_guard:
        _insert_interpreter_guard(transformed, gen)
    ast.fix_missing_locations(transformed)
    out_source = unparse(transformed)

    # Confirm the emitted module compiles and no longer carries the plaintext.
    verified = _verify_emitted(
        out_source, filename, targets, dispatch_alias, cipher_names, key_name, outer, original_codes
    )
    _assert_no_key_leak(out_source, key)

    return AdapterResult(
        source=out_source,
        env_name=env_name,
        key_name=key_name,
        dispatch_alias=dispatch_alias,
        provided_key_alias=provided_key_alias,
        targets=tuple(
            EncryptedTarget(final_name=n, cipher_const=cipher_names[n]) for n in verified
        ),
    )


# ---------------------------------------------------------------------------
# AST inspection
# ---------------------------------------------------------------------------


def _insert_interpreter_guard(tree: ast.Module, gen: _FreshNames) -> None:
    """Check bytecode identity before any runtime/provider or user initializer."""
    s, u, c, actual = (
        gen.fresh(n)
        for n in ("_pyobfus_sys", "_pyobfus_util", "_pyobfus_sysconfig", "_pyobfus_interpreter")
    )
    expected = (
        sys.implementation.name,
        sys.version_info[:2],
        importlib.util.MAGIC_NUMBER,
        str(sysconfig.get_config_var("Py_GIL_DISABLED")).lower() in ("1", "true"),
    )
    source = (
        f"import sys as {s}\nimport importlib.util as {u}\nimport sysconfig as {c}\n"
        f"{actual} = ({s}.implementation.name, {s}.version_info[:2], {u}.MAGIC_NUMBER, "
        f"str({c}.get_config_var('Py_GIL_DISABLED')).lower() in ('1', 'true'))\n"
        f"if {actual} != {expected!r}:\n"
        f"    raise ImportError('pyobfus L3 requires interpreter ' + repr({expected!r}) "
        f"+ '; target is ' + repr({actual}))\n"
    )
    index = 0
    if (
        tree.body
        and isinstance(tree.body[0], ast.Expr)
        and isinstance(tree.body[0].value, ast.Constant)
        and isinstance(tree.body[0].value.value, str)
    ):
        index = 1
    while (
        index < len(tree.body)
        and isinstance(tree.body[index], ast.ImportFrom)
        and (getattr(tree.body[index], "module", None) == "__future__")
    ):
        index += 1
    tree.body[index:index] = ast.parse(source).body


def _restamp_co_filename(code: types.CodeType, co_filename: str) -> types.CodeType:
    """Return ``code`` with ``co_filename`` set, recursively on nested code.

    Nested code (comprehensions, lambdas) is restamped too so no frame from the
    protected function reveals the build-time filename.
    """
    new_consts = tuple(
        _restamp_co_filename(const, co_filename) if isinstance(const, types.CodeType) else const
        for const in code.co_consts
    )
    return code.replace(co_filename=co_filename, co_consts=new_consts)


def _used_identifiers(tree: ast.Module) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, ast.arg):
            names.add(node.arg)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                names.add(alias.asname or alias.name.split(".")[0])
        elif isinstance(node, ast.Attribute):
            names.add(node.attr)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            # `except E as name:` binds and then deletes `name`; a helper reusing
            # it would be deleted out from under the module.
            names.add(node.name)
        elif isinstance(node, ast.alias) and node.asname:
            names.add(node.asname)
        else:
            # Structural pattern-match captures (MatchAs/MatchStar/MatchMapping
            # rest) bind names that are not Name nodes.
            for attr in ("name", "rest"):
                captured = getattr(node, attr, None)
                if isinstance(captured, str):
                    names.add(captured)
    return names


class _FreshNames:
    def __init__(self, used: set[str]) -> None:
        self._used = set(used)

    def fresh(self, base: str) -> str:
        candidate = base
        suffix = 0
        while candidate in self._used:
            suffix += 1
            candidate = f"{base}_{suffix}"
        self._used.add(candidate)
        return candidate


# ---------------------------------------------------------------------------
# Rewrite
# ---------------------------------------------------------------------------


def _rewrite_module(
    tree: ast.Module,
    *,
    targets: List[str],
    cipher_blobs: dict[str, bytes],
    cipher_names: dict[str, str],
    dispatch_alias: str,
    provided_key_alias: str,
    key_name: str,
    env_name: str,
) -> ast.Module:
    for path, stmt in definitions(tree):
        if path in cipher_names and isinstance(stmt, ast.FunctionDef):
            stmt.decorator_list.append(
                ast.Call(
                    func=ast.Name(id=dispatch_alias, ctx=ast.Load()),
                    args=[ast.Name(id=n, ctx=ast.Load()) for n in (cipher_names[path], key_name)],
                    keywords=[],
                )
            )
            stmt.body = _stub_body(stmt.body)

    insert_at = _after_prologue(tree)
    tree.body[insert_at:insert_at] = [
        ast.Assign(
            targets=[ast.Name(id=cipher_names[path], ctx=ast.Store())],
            value=ast.Constant(value=cipher_blobs[path]),
        )
        for path in targets
    ]
    # import ... as <alias> for both dispatch and provided_key, in one statement
    import_stmt = ast.ImportFrom(
        module=_RUNTIME_MODULE,
        names=[
            ast.alias(name=_DISPATCH_IMPORT, asname=dispatch_alias),
            ast.alias(name=_PROVIDED_KEY_IMPORT, asname=provided_key_alias),
        ],
        level=0,
    )
    # <key_name> = <provided_key_alias>("<env_name>")  -- direct key expression
    key_assign = ast.Assign(
        targets=[ast.Name(id=key_name, ctx=ast.Store())],
        value=ast.Call(
            func=ast.Name(id=provided_key_alias, ctx=ast.Load()),
            args=[ast.Constant(value=env_name)],
            keywords=[],
        ),
    )
    tree.body.insert(insert_at, key_assign)
    tree.body.insert(insert_at, import_stmt)
    return tree


def _stub_body(original_body: List[ast.stmt]) -> List[ast.stmt]:
    if (
        original_body
        and isinstance(original_body[0], ast.Expr)
        and isinstance(original_body[0].value, ast.Constant)
        and isinstance(original_body[0].value.value, str)
    ):
        return [original_body[0], ast.Pass()]
    return [ast.Pass()]


def _after_prologue(tree: ast.Module) -> int:
    index = 0
    if (
        tree.body
        and isinstance(tree.body[0], ast.Expr)
        and isinstance(tree.body[0].value, ast.Constant)
        and isinstance(tree.body[0].value.value, str)
    ):
        index = 1
    while (
        index < len(tree.body)
        and isinstance(tree.body[index], ast.ImportFrom)
        and getattr(tree.body[index], "module", None) == "__future__"
    ):
        index += 1
    return index


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------


def _verify_round_trip(name: str, blob: bytes, key: bytes, original: types.CodeType) -> None:
    decrypted = _decrypt_code(blob, key)
    if decrypted.co_name != name:
        raise CrossfileOpacityAdapterError(
            f"round-trip for {name!r} produced co_name {decrypted.co_name!r}"
        )
    if decrypted.co_freevars:
        raise CrossfileOpacityAdapterError(f"round-trip for {name!r} introduced free variables")
    for attr in ("co_argcount", "co_posonlyargcount", "co_kwonlyargcount", "co_flags"):
        if getattr(decrypted, attr) != getattr(original, attr):
            raise CrossfileOpacityAdapterError(f"round-trip for {name!r} changed {attr}")
    # marshal is not byte-stable across a re-dump (object interning differs),
    # so compare the bytecode directly and the forms normalized through one
    # loads/dumps cycle, which is stable.
    if decrypted.co_code != original.co_code or _marshal_normal(decrypted) != _marshal_normal(
        original
    ):
        raise CrossfileOpacityAdapterError(
            f"round-trip for {name!r} did not reproduce the original code object"
        )


def _marshal_normal(code: types.CodeType) -> bytes:
    """Marshal form normalized through one loads/dumps cycle (interning-stable)."""
    return marshal.dumps(marshal.loads(marshal.dumps(code)))


def _verify_emitted(
    out_source: str,
    filename: str,
    targets: Iterable[str],
    dispatch_alias: str,
    cipher_names: dict[str, str],
    key_name: str,
    outer: dict[str, list[str]],
    codes: dict[str, types.CodeType],
) -> list[str]:
    """Check the exact decorator stack and recompiled stub layout for each target."""
    from pyobfus.core.scoped_bindings import extract_code

    tree = ast.parse(out_source, filename)
    module = compile(tree, filename, "exec", dont_inherit=True)
    seen: set[str] = set()
    ancestors = {}
    for path, node in definitions(tree):
        ancestors[path] = node
        if path not in cipher_names:
            continue
        if path in seen or not isinstance(node, ast.FunctionDef) or not _is_stub_body(node.body):
            raise CrossfileOpacityAdapterError("Duplicate or invalid stub")
        expected = ast.parse(
            f"{dispatch_alias}({cipher_names[path]}, {key_name})", mode="eval"
        ).body
        if [ast.dump(d) for d in node.decorator_list] != [*outer[path], ast.dump(expected)]:
            raise CrossfileOpacityAdapterError("Invalid dispatch decorator stack")
        parts = path.split(".")
        chain = [ancestors[".".join(parts[:i])] for i in range(1, len(parts) + 1)]
        stub = extract_code(module, chain)
        signature = ("co_flags", "co_argcount", "co_posonlyargcount", "co_kwonlyargcount")
        if (
            stub.co_freevars
            or codes[path].co_freevars
            or any(getattr(stub, key) != getattr(codes[path], key) for key in signature)
        ):
            raise CrossfileOpacityAdapterError("Stub closure or flags mismatch")
        seen.add(path)
    refs = sum(isinstance(n, ast.Name) and n.id == dispatch_alias for n in ast.walk(tree))
    if seen != set(targets) or refs != len(seen):
        raise CrossfileOpacityAdapterError("Missing or unauthorized dispatch")
    return [path for path in targets if path in seen]


def _is_stub_body(body: List[ast.stmt]) -> bool:
    stmts = list(body)
    if (
        stmts
        and isinstance(stmts[0], ast.Expr)
        and isinstance(stmts[0].value, ast.Constant)
        and isinstance(stmts[0].value.value, str)
    ):
        stmts = stmts[1:]  # leading docstring is allowed
    return len(stmts) == 1 and isinstance(stmts[0], ast.Pass)


def _assert_no_key_leak(out_source: str, key: bytes) -> None:
    """Fail if the raw key appears in the emitted source in any common form.

    A regression guard on what the adapter itself emits -- byte literal, base64,
    hex, and (when decodable) the key's text spelling. It is not a scrubber for
    secrets the user put in their own source (e.g. a docstring that happens to
    equal the key); such content is the caller's responsibility and the design
    does not promise to remove it.
    """
    text = out_source
    representations = [
        repr(key),
        repr(bytes(key)),
        base64.b64encode(key).decode("ascii"),
        key.hex(),
    ]
    for codec in ("ascii", "utf-8", "latin-1"):
        try:
            representations.append(key.decode(codec))
        except UnicodeDecodeError:
            continue
    for rep in representations:
        if rep and rep in text:
            raise CrossfileOpacityAdapterError("the application key leaked into the emitted source")
