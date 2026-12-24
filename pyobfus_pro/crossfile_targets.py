"""Resolve scoped opacity candidates without executing application code."""

from __future__ import annotations

import ast
import inspect
import types
from collections import Counter
from dataclasses import dataclass, field

from pyobfus.core.crossfile_opacity import (
    BindingId,
    ModulePlan,
    TargetRejection,
    _binding_digest,
    _global_write_names,
    _has_nested_definition,
    import_identity,
)
from pyobfus.core.scoped_bindings import (
    DEFS,
    Definition,
    DefinitionRecord,
    definitions,
    extract_code,
    Scope,
    dotted,
    mutations,
)

HOOKS = {"__new__", "__init_subclass__", "__set_name__", "__class_getitem__"}
DYNAMIC = "dynamic_method_binding"
DECORATOR = "unsupported_method_decorator"


def decorator_ok(node: Definition, scopes: list[Scope], mutated: set[str]) -> bool:
    if not node.decorator_list:
        return True
    if len(node.decorator_list) != 1 or not isinstance(scopes[-1].node, ast.ClassDef):
        return False
    decorator = node.decorator_list[0]
    if not isinstance(decorator, ast.Name) and not (
        isinstance(decorator, ast.Attribute)
        and isinstance(decorator.value, ast.Name)
        and decorator.value.id == "builtins"
    ):
        return False
    dec = dotted(decorator)
    root, _, name = dec.rpartition(".")
    if name not in ("staticmethod", "classmethod") or root not in ("", "builtins"):
        return False
    if any(path == "builtins." + name or path.endswith(".builtins." + name) for path in mutated):
        return False
    for scope in reversed(scopes):
        if "*" in scope.imports:
            return False
        if scope.binds(root or name):
            return bool(
                root
                and scope.builtins
                and not scope.names[root]
                and root not in scope.stores | scope.deleted | scope.declarations
            )
    return not root


@dataclass
class Analysis:
    tree: ast.Module
    plan: ModulePlan
    functions: dict[str, Definition]
    codes: dict[str, types.CodeType]
    invalid: dict[str, str]
    records: dict[str, DefinitionRecord] = field(default_factory=dict)

    def attach(self, records: list[DefinitionRecord]) -> None:
        """Join the final compiled definitions back to the original plan."""
        final = {b.name: b for b in self.plan.selected}
        for item in records:
            binding = final.get(item.final_path)
            if (
                not binding
                or binding.lineno != item.final_line
                or binding.source_digest != item.final_digest
            ):
                raise ValueError("Final definition identity changed")
            self.records[item.final_path] = item


def analyze(
    module: str,
    source: str,
    filename: str,
    *,
    tree: ast.Module | None = None,
    changes: dict[str, str] | None = None,
) -> Analysis:
    tree = tree or ast.parse(source, filename)
    compiled = compile(tree, filename, "exec", dont_inherit=True)
    entries = list(definitions(tree))
    scopes = {"": Scope(tree)}
    scopes.update({path: Scope(node) for path, node in entries})
    invalid = mutations(scopes)
    for key, reason in (changes or {}).items():
        invalid.setdefault(key, reason)
    # Propagate locally provable custom metaclasses and class-creation hooks.
    host_reasons: dict[str, str] = {}
    for host_path, host in scopes.items():
        if not isinstance(host.node, ast.ClassDef):
            continue
        if host.node.keywords or host.node.decorator_list or host.binds("__prepare__"):
            host_reasons[host_path] = DYNAMIC
        elif any(host.binds(hook) for hook in HOOKS):
            host_reasons[host_path] = "unsupported_class_creation_hook"
        else:
            for base in host.node.bases:
                if dotted(base) in host_reasons:
                    host_reasons[host_path] = host_reasons[dotted(base)]
                    break
    globals_written = _global_write_names(tree)
    counts = Counter(path for path, _ in entries)
    selected = []
    rejected = []
    codes = {}
    functions: dict[str, Definition] = {}
    for path, node in entries:
        parts = path.split(".")
        parents = [scopes[".".join(parts[:i])] for i in range(len(parts))]
        owner = parents[-1]
        host_reason = next(
            (
                host_reasons[".".join(parts[:i])]
                for i in range(1, len(parts))
                if ".".join(parts[:i]) in host_reasons
            ),
            "",
        )
        if isinstance(node, ast.ClassDef):
            if any(k.arg == "metaclass" for k in node.keywords):
                for keyword in node.keywords:
                    meta = scopes.get(dotted(keyword.value))
                    if meta and keyword.arg == "metaclass":
                        for item in ast.walk(meta.node):
                            if (
                                isinstance(item, ast.Subscript)
                                and isinstance(item.ctx, ast.Store)
                                and isinstance(item.slice, ast.Constant)
                                and isinstance(item.slice.value, str)
                            ):
                                invalid[path + "." + item.slice.value] = DYNAMIC
                            if (
                                isinstance(item, ast.Call)
                                and dotted(item.func) in ("setattr", "builtins.setattr")
                                and len(item.args) >= 2
                                and isinstance(item.args[1], ast.Constant)
                                and isinstance(item.args[1].value, str)
                            ):
                                invalid[path + "." + item.args[1].value] = DYNAMIC
            continue
        functions[path] = node
        name = node.name
        reason = ""
        if any(
            i >= 1
            and isinstance(s.node, ast.ClassDef)
            and any(isinstance(p.node, ast.ClassDef) for p in parents[: i - 1])
            and isinstance(parents[i - 1].node, (ast.FunctionDef, ast.AsyncFunctionDef))
            for i, s in enumerate(parents)
        ):
            reason = "unsupported_nested_class"
        elif _has_nested_definition(node):
            reason = "nested_def_or_class"
        elif node not in getattr(owner.node, "body", []) or any(
            s.node not in getattr(parents[i - 1].node, "body", [])
            for i, s in enumerate(parents)
            if i
        ):
            reason = "method_not_stable"
        elif counts[path] != 1 or any(
            counts[".".join(parts[:i])] != 1 for i in range(1, len(parts))
        ):
            reason = "duplicate_module_binding"
        elif any(
            parts[i] in scope.stores | scope.deleted | scope.imports | scope.declarations
            for i, scope in enumerate(parents[:-1])
        ):
            reason = "method_not_stable"
        elif path in invalid:
            reason = invalid[path]
        elif name in owner.declarations or name in owner.stores:
            # Reuse legacy reason code for class/function scopes as well.
            reason = "rebound_at_module_level"
        elif name in owner.deleted:
            reason = "deleted_at_module_level"
        elif name in owner.imports:
            reason = "shadowed_by_import"
        elif len(parents) == 1 and name in globals_written:
            reason = "global_write_elsewhere"
        elif host_reason:
            reason = host_reason
        elif not decorator_ok(node, parents, set(invalid)):
            reason = DECORATOR if len(parts) > 1 else "decorated_function"
        elif any(getattr(s.node, "type_params", []) for s in parents) or getattr(
            node, "type_params", []
        ):
            reason = "generic_type_params"
        else:
            chain = [s.node for s in parents if isinstance(s.node, DEFS)]
            code = extract_code(compiled, [*chain, node])
            if code.co_flags & (inspect.CO_COROUTINE | inspect.CO_ASYNC_GENERATOR):
                reason = "async_function"
            elif code.co_flags & inspect.CO_GENERATOR:
                reason = "generator_function"
            elif "__class__" in code.co_freevars:
                reason = "unsupported_class_cell_usage"
            elif code.co_freevars:
                reason = "closure_captures_locals"
            else:
                codes[path] = code
        if reason:
            invalid[path] = reason
            rejected.append(TargetRejection(module, path, node.lineno, reason))
        else:
            selected.append(BindingId(module, path, node.lineno, _binding_digest(source, node)))
    plan = ModulePlan(module, import_identity(module), tuple(selected), tuple(rejected))
    return Analysis(tree, plan, functions, codes, invalid)


def check_selection(analysis: Analysis, paths: list[str]) -> None:
    requested = set(paths)
    for path in paths:
        if any(
            path.startswith(parent + ".") for parent in requested if parent in analysis.functions
        ):
            raise ValueError("overlapping_encrypted_targets")
    for path in paths:
        if path not in analysis.codes:
            raise ValueError(analysis.invalid.get(path, "not an unconditional top-level function"))
    if len({path.split(".")[-1] for path in paths}) != len(paths):
        raise ValueError("ambiguous_traceback_identity")
