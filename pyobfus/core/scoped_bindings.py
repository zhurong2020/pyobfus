"""Definition correspondence across rename, code generation and recompilation."""

from __future__ import annotations

import ast
import inspect
import types
from collections import Counter
from dataclasses import dataclass, field
from typing import Iterator, Union

from .crossfile_opacity import BindingId, _binding_digest, _iter_scope, import_identity

Definition = Union[ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef]
DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


@dataclass(frozen=True)
class DefinitionRecord:
    file_key: str
    binding: BindingId
    final_path: str
    final_name: str
    final_line: int
    final_digest: str


def definitions(tree: ast.AST, prefix: str = "") -> Iterator[tuple[str, Definition]]:
    for node in ast.iter_child_nodes(tree):
        scope = prefix
        if isinstance(node, DEFS):
            scope = f"{prefix}.{node.name}" if prefix else node.name
            yield scope, node
        yield from definitions(node, scope)


def mark_definitions(tree: ast.Module, source: str, module: str) -> None:
    identities: dict[str, tuple[str, int]] = {}
    for path, node in definitions(tree):
        parent = path.rpartition(".")[0]
        node.__dict__["_original_parent"] = identities.get(parent)
        identities[path] = (path, node.lineno)
        node.__dict__["_original_binding"] = BindingId(
            module, path, node.lineno, _binding_digest(source, node)
        )


def correspondence(tree: ast.Module, emitted: str, file_key: str) -> list[DefinitionRecord]:
    before = list(definitions(tree))
    after = list(definitions(ast.parse(emitted)))
    if len(before) != len(after):
        raise ValueError("Definition structure changed during emission")
    result = []
    identities: dict[str, tuple[str, int]] = {}
    for (path, node), (final_path, final) in zip(before, after):
        binding = getattr(node, "_original_binding", None)
        if binding is None:
            continue  # generated helper
        parent = path.rpartition(".")[0]
        if (parent and parent not in identities) or identities.get(parent) != getattr(
            node, "_original_parent", None
        ):
            raise ValueError("Definition moved across scopes")
        identities[path] = (binding.name, binding.lineno)
        if path != final_path or type(node) is not type(final):
            raise ValueError("Definition changed during emission")
        result.append(
            DefinitionRecord(
                file_key, binding, path, final.name, final.lineno, _binding_digest(emitted, final)
            )
        )
    return result


def resolve_records(
    file_key: str, requested: tuple[BindingId, ...], records: list[DefinitionRecord]
) -> list[DefinitionRecord]:
    """Require a bijection, including explicit unchanged names."""
    by_binding = {item.binding: item for item in records}
    if len(by_binding) != len(records):
        raise ValueError("Duplicate definition correspondence")
    result = []
    for binding in requested:
        item = by_binding.get(binding)
        if (
            item is None
            or item.file_key != file_key
            or item.final_path.split(".")[-1] != item.final_name
            or item.final_path.count(".") != binding.name.count(".")
        ):
            raise ValueError("Missing or inconsistent definition correspondence")
        result.append(item)
    if len({r.final_path for r in result}) != len(result):
        raise ValueError("Non-unique final definition")
    return result


def extract_code(module: types.CodeType, chain: list[Definition]) -> types.CodeType:
    """Match each lexical level independently, including decorated definitions."""
    parent = module
    for node in chain:
        first = min([node.lineno] + [d.lineno for d in node.decorator_list])
        matches = [
            code
            for code in parent.co_consts
            if isinstance(code, types.CodeType)
            and code.co_name == node.name
            and code.co_firstlineno == first
            and bool(code.co_flags & inspect.CO_NEWLOCALS) == (not isinstance(node, ast.ClassDef))
        ]
        if len(matches) != 1:
            raise ValueError("Ambiguous or missing compiled definition")
        parent = matches[0]
        if not isinstance(node, ast.ClassDef):
            args = node.args
            if (
                parent.co_argcount != len(args.posonlyargs) + len(args.args)
                or parent.co_posonlyargcount != len(args.posonlyargs)
                or parent.co_kwonlyargcount != len(args.kwonlyargs)
                or bool(parent.co_flags & inspect.CO_VARARGS) != bool(args.vararg)
                or bool(parent.co_flags & inspect.CO_VARKEYWORDS) != bool(args.kwarg)
            ):
                raise ValueError("Compiled signature mismatch")
    return parent


def dotted(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return f"{dotted(node.value)}.{node.attr}"
    return ""


@dataclass
class Scope:
    node: ast.AST
    stores: set[str] = field(default_factory=set)
    deleted: set[str] = field(default_factory=set)
    imports: set[str] = field(default_factory=set)
    declarations: set[str] = field(default_factory=set)
    names: Counter[str] = field(default_factory=Counter)
    builtins: bool = False

    def __post_init__(self) -> None:
        if isinstance(self.node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            self.stores.update(
                arg.arg for arg in ast.walk(self.node.args) if isinstance(arg, ast.arg)
            )
        body = getattr(self.node, "body", [])
        for node in _iter_scope(self.node):
            if isinstance(node, DEFS):
                self.names[node.name] += 1
            elif isinstance(node, ast.Name):
                if isinstance(node.ctx, ast.Store):
                    self.stores.add(node.id)
                elif isinstance(node.ctx, ast.Del):
                    self.deleted.add(node.id)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in node.names:
                    name = alias.asname or alias.name.split(".")[0]
                    if name == "builtins":
                        self.builtins = (
                            isinstance(node, ast.Import)
                            and alias.name == "builtins"
                            and node in body
                            and name not in self.imports
                        )
                    self.imports.add(name)
            elif isinstance(node, (ast.Global, ast.Nonlocal)):
                self.declarations.update(node.names)
            elif isinstance(node, ast.ExceptHandler) and node.name:
                self.stores.add(node.name)
            elif type(node).__name__.startswith("Match"):
                captured = getattr(node, "name", None) or getattr(node, "rest", None)
                if captured:
                    self.stores.add(captured)

    def binds(self, name: str) -> bool:
        return bool(
            self.names[name]
            or name in self.stores | self.imports | self.deleted | self.declarations
        )


def mutations(scopes: dict[str, Scope]) -> dict[str, str]:
    """Index both endpoints, including requested names without a def."""
    result: dict[str, str] = {}
    aliases: list[tuple[str, str]] = []
    for prefix, scope in scopes.items():

        def resolve(name: str) -> str:
            start = prefix
            while start:
                if scopes[start].binds(name.split(".")[0]):
                    return start + "." + name
                start = start.rpartition(".")[0]
            return name

        for node in _iter_scope(scope.node):
            if isinstance(node, ast.Nonlocal):
                for name in node.names:
                    outer = prefix.rpartition(".")[0]
                    while outer:
                        parent = scopes[outer]
                        if (
                            not isinstance(parent.node, ast.ClassDef)
                            and parent.binds(name)
                            and name not in parent.declarations
                        ):
                            if (
                                name in scope.stores | scope.deleted | scope.imports
                                or scope.names[name]
                            ):
                                result[outer + "." + name] = "nonlocal_target"
                            break
                        outer = outer.rpartition(".")[0]
            if isinstance(node, ast.Attribute) and isinstance(node.ctx, (ast.Store, ast.Del)):
                result.setdefault(resolve(dotted(node)), "dynamic_method_binding")
            if (
                isinstance(node, ast.Call)
                and dotted(node.func) in ("setattr", "builtins.setattr")
                and len(node.args) >= 2
                and isinstance(node.args[1], ast.Constant)
                and isinstance(node.args[1].value, str)
            ):
                result[resolve(dotted(node.args[0])) + "." + node.args[1].value] = (
                    "dynamic_method_binding"
                )
            if isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr)) and node.value:
                src = dotted(node.value)
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                for target in targets:
                    dest = dotted(target)
                    if not dest or not src:
                        continue
                    source = resolve(src)
                    aliases.append((source, resolve(dest)))
    for source, destination in aliases:
        if (source in scopes and not isinstance(scopes[source].node, ast.ClassDef)) or result.get(
            source
        ) == "rebound_method_alias":
            result.setdefault(source, "rebound_method_alias")
            result[destination] = "rebound_method_alias"
    return result


def imported_method_writes(trees: dict[str, ast.Module]) -> dict[str, str]:
    """Resolve direct references through project imports without loading modules."""
    owners = {import_identity(module): module for module in trees}
    classes = {
        f"{module}.{path}"
        for module, tree in trees.items()
        for path, node in definitions(tree)
        if isinstance(node, ast.ClassDef)
    }
    methods = {
        f"{module}.{path}"
        for module, tree in trees.items()
        for path, node in definitions(tree)
        if not isinstance(node, ast.ClassDef) and f"{module}.{path.rpartition('.')[0]}" in classes
    }
    changes: dict[str, str] = {}
    for module, tree in trees.items():
        imports: dict[str, str] = {}
        for stmt in tree.body:
            if isinstance(stmt, ast.Import):
                for alias in stmt.names:
                    root = alias.name.split(".")[0]
                    imports[alias.asname or root] = alias.name if alias.asname else root
            elif isinstance(stmt, ast.ImportFrom):
                base = stmt.module or ""
                if stmt.level:
                    package = module.split(".")[: -stmt.level]
                    base = ".".join(package + ([base] if base else []))
                for alias in stmt.names:
                    imports[alias.asname or alias.name] = f"{base}.{alias.name}"

        def imported(name: str) -> str:
            first, sep, rest = name.partition(".")
            if first not in imports:
                return ""
            qualified = imports[first] + sep + rest
            owner, _, member = qualified.rpartition(".")
            mod, _, cls = owner.rpartition(".")
            path = f"{owners.get(mod,mod)}.{cls}"
            return f"{path}.{member}" if path in classes else ""

        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and isinstance(node.ctx, (ast.Store, ast.Del)):
                target = imported(dotted(node))
                if target:
                    changes.setdefault(target, "dynamic_method_binding")
            if (
                isinstance(node, ast.Call)
                and dotted(node.func) in ("setattr", "builtins.setattr")
                and len(node.args) >= 2
                and isinstance(node.args[1], ast.Constant)
                and isinstance(node.args[1].value, str)
            ):
                target = imported(dotted(node.args[0]) + "." + node.args[1].value)
                if target:
                    changes[target] = "dynamic_method_binding"
            if isinstance(node, ast.Assign):
                source = imported(dotted(node.value))
                if source in methods:
                    changes[source] = "rebound_method_alias"
                    for lhs in node.targets:
                        dest = dotted(lhs)
                        if dest:
                            changes[imported(dest) or f"{module}.{dest}"] = "rebound_method_alias"
    return changes
