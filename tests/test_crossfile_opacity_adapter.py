"""Slice C tests: the Pro crossfile-opacity adapter.

The adapter encrypts an explicit set of final (renamed) top-level functions and
rewrites the module so each becomes an L3 stub keyed by the application-provided
runtime key. No user code runs during the build; these tests do exec the
*emitted* module to prove lazy materialization works, always resetting the
process-wide key provider afterwards.
"""

from __future__ import annotations

import secrets

import pytest

import pyobfus_runtime
from pyobfus_pro.crossfile_opacity_adapter import (
    CrossfileOpacityAdapterError,
    encrypt_targets,
)

ENV = "APP_L3_KEY"


def _build(source, targets, key=None):
    key = key or secrets.token_bytes(32)
    return key, encrypt_targets(source, targets, key=key, env_name=ENV)


def _exec_with_provider(source, key):
    """Exec the emitted module with a key provider registered; return its ns."""
    pyobfus_runtime.set_key_provider(lambda: key)
    try:
        ns: dict = {}
        exec(compile(source, "<emitted>", "exec"), ns)  # noqa: S102 -- our own emitted source
        return ns
    finally:
        pyobfus_runtime.set_key_provider(None)


# --------------------------------------------------------------------------
# End-to-end: the encrypted target runs correctly with the app key
# --------------------------------------------------------------------------


def test_encrypted_target_materializes_and_runs():
    src = "def f(x):\n    return x * 3\ndef g(x):\n    return x + 1\n"
    key, res = _build(src, ["f"])
    ns = _exec_with_provider(res.source, key)
    assert ns["f"](5) == 15  # decrypted on first call
    assert ns["f"](5) == 15  # cached path on second call
    assert ns["g"](5) == 6  # untouched plain function


def test_wrong_key_fails_at_first_call_not_import():
    src = "def f(x):\n    return x * 3\n"
    key, res = _build(src, ["f"])
    # A provider that returns a valid-length but wrong key: import succeeds
    # (the key assignment just stores bytes); the first call fails to decrypt.
    pyobfus_runtime.set_key_provider(lambda: secrets.token_bytes(32))
    try:
        ns: dict = {}
        exec(compile(res.source, "<emitted>", "exec"), ns)  # noqa: S102
        with pytest.raises(Exception):
            ns["f"](5)
    finally:
        pyobfus_runtime.set_key_provider(None)


def test_defaults_kwonly_and_annotations_survive():
    src = "def f(a, b=5, *, c=10):\n" "    return a + b + c\n"
    key, res = _build(src, ["f"])
    ns = _exec_with_provider(res.source, key)
    assert ns["f"](1) == 16  # defaults b=5, c=10 applied
    assert ns["f"](1, 2, c=3) == 6


def test_multiple_targets_each_materialize():
    src = "def a(n):\n    return n - 1\ndef b(n):\n    return n * n\ndef c(n):\n    return n\n"
    key, res = _build(src, ["a", "b"])
    assert {t.final_name for t in res.targets} == {"a", "b"}
    ns = _exec_with_provider(res.source, key)
    assert ns["a"](10) == 9
    assert ns["b"](4) == 16
    assert ns["c"](7) == 7


def test_docstring_preserved_on_stub_before_first_call():
    src = 'def f(x):\n    """keep me."""\n    return x\n'
    key, res = _build(src, ["f"])
    pyobfus_runtime.set_key_provider(lambda: key)
    try:
        ns: dict = {}
        exec(compile(res.source, "<emitted>", "exec"), ns)  # noqa: S102
        assert ns["f"].__doc__ == "keep me."  # visible before first call
        assert ns["f"](3) == 3
    finally:
        pyobfus_runtime.set_key_provider(None)


# --------------------------------------------------------------------------
# Direct key expression; the raw key never appears in the source
# --------------------------------------------------------------------------


def test_source_uses_direct_provided_key_expression_not_raw_constant():
    key, res = _build("def f(x):\n    return x\n", ["f"])
    text = res.source
    assert (
        f'{res.provided_key_alias}("{ENV}")' in text or f"{res.provided_key_alias}('{ENV}')" in text
    )
    assert "_LAYER_KEY" not in text
    # No raw key in any common representation.
    import base64

    for rep in (repr(key), base64.b64encode(key).decode(), key.hex()):
        assert rep not in text


def test_future_and_docstring_prologue_stay_ahead_of_injected_code():
    src = (
        '"""module doc."""\n'
        "from __future__ import annotations\n"
        "def f(x: int) -> int:\n    return x + 1\n"
    )
    key, res = _build(src, ["f"])
    lines = [ln for ln in res.source.splitlines() if ln.strip()]
    assert lines[0].strip() == '"""module doc."""'
    assert lines[1].strip() == "from __future__ import annotations"
    # The emitted module still compiles and runs.
    ns = _exec_with_provider(res.source, key)
    assert ns["f"](4) == 5


# --------------------------------------------------------------------------
# Name-collision safety
# --------------------------------------------------------------------------


def test_names_do_not_collide_with_user_identifiers():
    src = (
        "_l3_dispatch = 1\n"
        "provided_key = 2\n"
        "_pyobfus_l3_key = 3\n"
        "def f(x):\n    return x + _l3_dispatch + provided_key + _pyobfus_l3_key\n"
    )
    key, res = _build(src, ["f"])
    assert res.key_name != "_pyobfus_l3_key"
    assert res.dispatch_alias not in {"_l3_dispatch", "provided_key"}
    ns = _exec_with_provider(res.source, key)
    assert ns["f"](0) == 1 + 2 + 3  # user globals intact


# --------------------------------------------------------------------------
# Explicit-target discipline and errors
# --------------------------------------------------------------------------


def test_unknown_target_rejected():
    with pytest.raises(CrossfileOpacityAdapterError):
        _build("def f(x):\n    return x\n", ["nonexistent"])


def test_ambiguous_target_also_bound_at_module_level_rejected():
    # f is both a def and reassigned at module level -> ambiguous.
    with pytest.raises(CrossfileOpacityAdapterError):
        _build("def f(x):\n    return x\nf = None\n", ["f"])


def test_target_also_imported_rejected():
    with pytest.raises(CrossfileOpacityAdapterError):
        _build("from os import f\ndef f(x):\n    return x\n", ["f"])


def test_bad_key_length_rejected():
    with pytest.raises(ValueError):
        encrypt_targets("def f(x):\n    return x\n", ["f"], key=b"short", env_name=ENV)


def test_empty_targets_rejected():
    with pytest.raises(CrossfileOpacityAdapterError):
        _build("def f(x):\n    return x\n", [])


def test_empty_env_name_rejected():
    with pytest.raises(CrossfileOpacityAdapterError):
        encrypt_targets(
            "def f(x):\n    return x\n", ["f"], key=secrets.token_bytes(32), env_name=""
        )


def test_does_not_run_user_module_at_build_time():
    # A top-level reference to an undefined name raises NameError only if the
    # module is executed; compiling it is fine. Building must compile, not exec.
    src = "undefined_name_at_runtime\ndef f(x):\n    return x\n"
    key, res = _build(src, ["f"])
    assert res.targets[0].final_name == "f"


# --------------------------------------------------------------------------
# Regressions for the slice-C review findings
# --------------------------------------------------------------------------


def test_target_rebound_in_module_control_flow_rejected():
    # f is rebound inside module-level control flow -> unstable -> must reject.
    src = "def f():\n    return 1\nif True:\n    f = lambda: 2\n"
    with pytest.raises(CrossfileOpacityAdapterError):
        _build(src, ["f"])


def test_generator_target_rejected():
    with pytest.raises(CrossfileOpacityAdapterError):
        _build("def f():\n    yield 1\n", ["f"])


def test_decorated_target_rejected():
    src = "import functools\n@functools.cache\ndef f():\n    return 1\n"
    with pytest.raises(CrossfileOpacityAdapterError):
        _build(src, ["f"])


def test_trivial_function_bodies_are_accepted():
    # A stub can compile to the same bytecode as a trivial original; that must
    # not be mistaken for "plaintext still shipped".
    for src in ("def f():\n    return None\n", 'def f():\n    """d"""\n    return 123\n'):
        key, res = _build(src, ["f"])
        ns = _exec_with_provider(res.source, key)
        # Runs correctly after decryption.
        assert ns["f"]() in (None, 123)


def test_fresh_names_avoid_except_handler_binding():
    # An except handler binds (then deletes) its name at module scope; a helper
    # reusing it would be deleted out from under the module and NameError.
    src = (
        "try:\n    raise ValueError()\nexcept ValueError as _pyobfus_l3_key:\n    pass\n"
        "def f(x):\n    return x + 1\n"
    )
    key, res = _build(src, ["f"])
    assert res.key_name != "_pyobfus_l3_key"
    ns = _exec_with_provider(res.source, key)  # imports without NameError
    assert ns["f"](1) == 2


@pytest.fixture(autouse=True)
def _authorized_transform(active_pro_trial):
    """Transform unit tests run with a synthetic trial in the test home."""


@pytest.mark.parametrize(
    "source,path,reason",
    [
        (
            "def outer():\n def target(): return 1\n def writer():\n  nonlocal target\n  target=None",
            "outer.target",
            "nonlocal_target",
        ),
        ("def outer(x):\n def f(): return x", "outer.f", "closure_captures_locals"),
        (
            "def factory(x):\n class K:\n  @staticmethod\n  def m(): return x",
            "factory.K.m",
            "closure_captures_locals",
        ),
        (
            "def factory(x):\n class K:\n  def m(self): return super(),x",
            "factory.K.m",
            "unsupported_class_cell_usage",
        ),
        ("class C:\n def m(self): return __class__", "C.m", "unsupported_class_cell_usage"),
        ("class C:\n def m(self): return super(C,self)", "C.m", "unsupported_class_cell_usage"),
        ("class C:\n def m(self): return super()", "C.m", "unsupported_class_cell_usage"),
        ("class C:\n @staticmethod\n def m(): yield 1", "C.m", "generator_function"),
        ("class C:\n @staticmethod\n async def m(): return 1", "C.m", "async_function"),
        ("class C:\n def m(self): yield super()", "C.m", "generator_function"),
        (
            "class C:\n @property\n def m(self): yield super()",
            "C.m",
            "unsupported_method_decorator",
        ),
        ("class C:\n @custom\n def m(self): pass", "C.m", "unsupported_method_decorator"),
        (
            "class C:\n @classmethod\n @staticmethod\n def m(): pass",
            "C.m",
            "unsupported_method_decorator",
        ),
        (
            "class C:\n staticmethod=lambda f:f\n @staticmethod\n def m(): pass",
            "C.m",
            "unsupported_method_decorator",
        ),
        (
            "def factory(staticmethod):\n class C:\n  @staticmethod\n  def m(): pass",
            "factory.C.m",
            "unsupported_method_decorator",
        ),
        ("def outer():\n @staticmethod\n def f(): pass", "outer.f", "unsupported_method_decorator"),
        ("def outer():\n def f(): pass", "outer", "nested_def_or_class"),
        ("def outer():\n def f(): pass", "outer outer.f", "overlapping_encrypted_targets"),
        (
            "class A:\n def m(self): pass\nclass B:\n def m(self): pass",
            "A.m B.m",
            "ambiguous_traceback_identity",
        ),
        ("class C:\n def m(self): pass\n alias=m", "C.m", "rebound_method_alias"),
        ("class C:\n def m(self): pass\n alias=m", "C.alias", "rebound_method_alias"),
        ("class C:\n @property\n def m(self): pass\n alias=m", "C.m", "rebound_method_alias"),
        ("class C:\n def m(self): pass\n del m", "C.m", "deleted_at_module_level"),
        ("class C:\n def m(self): pass\n import x as m", "C.m", "shadowed_by_import"),
        ("class C:\n def m(self): pass\n m=None", "C.m", "rebound_at_module_level"),
        ("class C:\n def m(self): pass\n def m(self): pass", "C.m", "duplicate_module_binding"),
        ("class C:\n if True:\n  def m(self): pass", "C.m", "method_not_stable"),
        ("class C:\n def m(self): pass\nC.m=None", "C.m", "dynamic_method_binding"),
        (
            "class C:\n def f(self):\n  class D:\n   def m(self): pass",
            "C.f.D.m",
            "unsupported_nested_class",
        ),
        ("class C(metaclass=Meta):\n def m(self): pass", "C.m", "dynamic_method_binding"),
        (
            "class C:\n def __prepare__(self): pass\n def m(self): pass",
            "C.m",
            "dynamic_method_binding",
        ),
    ],
)
def test_scoped_rejections(source, path, reason):
    with pytest.raises(CrossfileOpacityAdapterError, match=reason):
        _build(source, path.split())


@pytest.mark.parametrize(
    "hook", ["__new__", "__set_name__", "__class_getitem__", "__init_subclass__"]
)
def test_whole_host_rejected(hook):
    with pytest.raises(CrossfileOpacityAdapterError, match="unsupported_class_creation_hook"):
        _build(f"class C:\n def {hook}(self): pass\n def m(self): pass", ["C.m"])


def test_scoped_dispatch_and_early_nested_definition():
    import ast

    source = """
import builtins
s = super
class Base:
    def m(self): return 7
class C(Base):
    __slots__ = ()
    def m(self): return s(C,self).m()+1
    @classmethod
    def cm(cls,x=2): return cls.__name__,x
    @builtins.staticmethod
    def sm(x,*,factor=3):
        if x < 0: raise ValueError(x)
        return x*factor
def factory():
    class K:
        @staticmethod
        def answer(): return 42
    return K
def outer():
    def inner(x=2): return x+1
    return inner
early = outer()()
"""
    key, result = _build(source, ["C.m", "C.cm", "C.sm", "outer.inner", "factory.K.answer"])
    ns = _exec_with_provider(result.source, key)
    assert ns["C"]().m() == 8
    assert ns["C"].cm() == ("C", 2)
    assert ns["C"]().sm(4, factor=2) == 8
    with pytest.raises(ValueError):
        ns["C"].sm(-1)
    with pytest.raises(TypeError):
        ns["C"].sm(2, 3)
    assert ns["factory"]().answer() == 42
    assert ns["early"] == 3
    first, second = ns["outer"](), ns["outer"]()
    assert first is not second and first(4) == second(4) == 5
    assert hasattr(first, "__wrapped__")
    assert result.source.index(result.key_name) < result.source.index("import builtins")
    for node in ast.walk(ast.parse(result.source)):
        if isinstance(node, ast.FunctionDef) and node.name in ("cm", "sm"):
            assert len(node.decorator_list) == 2
            assert node.decorator_list[-1].func.id == result.dispatch_alias


@pytest.mark.parametrize("target", ["Base.m", "Derived.m"])
def test_override_independent(target):
    key, result = _build(
        "class Base:\n def m(self): return 1\nclass Derived(Base):\n def m(self): return 2",
        [target],
    )
    ns = _exec_with_provider(result.source, key)
    for i, name in enumerate(("Base", "Derived"), 1):
        assert ns[name]().m() == i
        assert hasattr(ns[name].m, "__wrapped__") == target.startswith(name)


@pytest.mark.parametrize("fault", ["key", "extra", "outer", "missing", "args"])
def test_dispatch_verification_rejects_corruption(monkeypatch, fault):
    import ast
    from pyobfus_pro import crossfile_opacity_adapter as adapter

    original = adapter.unparse

    def corrupt(tree):
        method = next(node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef))
        dispatch = method.decorator_list[-1]
        if fault == "key":
            dispatch.args[1] = dispatch.args[0]
        elif fault == "extra":
            tree.body.append(ast.Expr(dispatch))
        elif fault == "outer":
            method.decorator_list.reverse()
        elif fault == "missing":
            method.decorator_list.pop()
        else:
            dispatch.args.append(ast.Constant(1))
        return original(ast.fix_missing_locations(tree))

    monkeypatch.setattr(adapter, "unparse", corrupt)
    with pytest.raises(CrossfileOpacityAdapterError, match="dispatch"):
        _build("class C:\n @classmethod\n def m(cls): return 1", ["C.m"])


def test_final_collision_after_two_distinct_original_bindings():
    import ast
    from pyobfus.core.scoped_bindings import mark_definitions, correspondence, resolve_records
    from pyobfus_pro.crossfile_targets import analyze, check_selection

    source = "class A:\n def left(self): return 1\nclass B:\n def right(self): return 2"
    plan = analyze("a", source, "a.py").plan
    tree = ast.parse(source)
    mark_definitions(tree, source, "a")
    for cls in tree.body:
        cls.body[0].name = "shared"
    emitted = ast.unparse(tree)
    records = correspondence(tree, emitted, "a.py")
    resolved = resolve_records("a.py", plan.selected, records)
    final = analyze("a", emitted, "a.py")
    final.attach(resolved)
    with pytest.raises(ValueError, match="ambiguous_traceback_identity"):
        check_selection(final, [r.final_path for r in resolved])


def test_extraction_rejects_duplicate_code_const():
    import ast
    from pyobfus.core.scoped_bindings import extract_code

    tree = ast.parse("def f(x=lambda:1): return x()")
    code = compile(tree, "a.py", "exec")
    assert extract_code(code, tree.body).co_name == "f"
    with pytest.raises(ValueError, match="Ambiguous"):
        extract_code(code.replace(co_consts=code.co_consts * 2), tree.body)


def test_local_and_global_class_spellings_have_no_cell():
    key, result = _build(
        "class C:\n def local(self):\n  __class__=3\n  return __class__\n def glob(self):\n  global __class__\n  return __class__\n__class__=4",
        ["C.local", "C.glob"],
    )
    obj = _exec_with_provider(result.source, key)["C"]()
    assert (obj.local(), obj.glob()) == (3, 4)
