"""Check what is about to be shipped, not the source it came from.

``--check`` scans source before a build. This module looks at the thing you
deliver (an output directory or a wheel) after packaging, and reports files
that should not be there or that the build did not produce:

- a pyobfus mapping file (it restores every original name),
- a private key (``--scrub-traceback`` writes one next to each output),
- an original source file (when a provenance manifest gives the input hashes),
- Python files the build report does not list as outputs,
- Pro protections the build report says were skipped.

It reads files and hashes them; it never imports or runs them, needs no
network, and never prints file contents. It is a check for known mistakes,
not a security scanner: an empty result does not mean the delivery is safe.
Use credential scanners (gitleaks, TruffleHog) and wheel linters
(check-wheel-contents) alongside it.
"""

from __future__ import annotations

import hashlib
import importlib.util
import io
import json
import marshal
import os
import re
import stat
import struct
import sys
import zipfile
import zlib
from dataclasses import asdict, dataclass
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, BinaryIO, Dict, Iterator, List, Optional, Tuple

from .sensitive_assets import SensitiveAssets

DELIVERY_CHECK_FORMAT = "pyobfus-delivery-check"
DELIVERY_CHECK_VERSION = 1

# Finding codes. Consumers branch on these, not on the message text.
MAPPING_FILE = "delivery.mapping_file"
PRIVATE_KEY = "delivery.private_key"
ORIGINAL_SOURCE = "delivery.original_source"
UNRECORDED_PYTHON = "delivery.unrecorded_python"
MISSING_OUTPUT = "delivery.missing_output"
FUSION_SKIPPED = "delivery.fusion_skipped"
L3_PARTIAL = "delivery.l3_partial"
BYTECODE_PRESENT = "delivery.bytecode_present"
BYTECODE_ORIGIN_UNKNOWN = "delivery.bytecode_origin_unknown"
FROZEN_UNINSPECTED = "delivery.frozen_uninspected"
L3_BUILD_MISMATCH = "delivery.l3_build_mismatch"
L3_UNVERIFIED_FROZEN = "delivery.l3_unverified_frozen"

_MAX_JSON_BYTES = 20 * 1024 * 1024
_PEM_PRIVATE_MARKER = b"PRIVATE KEY-----"  # PKCS#8, RSA, EC, OPENSSH
_WHEEL_METADATA_SUFFIXES = (".dist-info/RECORD", ".dist-info/WHEEL", ".dist-info/METADATA")
_MAX_BYTECODE_COMPARE = 64
_MAX_SOURCE_COMPARE_BYTES = 1024 * 1024
_MAX_DELIVERY_ENTRIES = 100_000
_MAX_ENTRY_BYTES = 256 * 1024 * 1024
_MAX_TOTAL_BYTES = 1024 * 1024 * 1024
_CACHE_PYC = re.compile(r"^(.+)\.cpython-\d+(?:\.opt-\d+)?\.pyc$")
_PYINSTALLER_COOKIE_MAGIC = b"MEI\014\013\012\013\016"
_PYINSTALLER_COOKIE = struct.Struct("!8sIIII64s")
_PYINSTALLER_TOC_ENTRY = struct.Struct("!IIIIBc")
_MAX_FROZEN_TOC_BYTES = 20 * 1024 * 1024
_MAX_FROZEN_MEMBER_BYTES = 64 * 1024 * 1024
_MAX_FROZEN_TOTAL_BYTES = 256 * 1024 * 1024
_MAX_FROZEN_EXECUTABLES = 32

LIMITATIONS = (
    "Finds known pyobfus mistakes only; an empty result does not mean the delivery is safe.",
    "Does not look for credentials in strings; use gitleaks or TruffleHog.",
    "Original source is recognised only by exact hash, and only with --provenance-manifest.",
    "Files are read and hashed, never imported or executed.",
    "PyInstaller CArchive top-level members are checked with bounds; embedded PYZ and bytecode are never unmarshalled.",
    "Unsafe paths, special files and resource limits abort inspection, never produce a clean result.",
)


@dataclass(frozen=True)
class Finding:
    code: str
    severity: str  # "high" | "medium" | "info"
    path: str  # path inside the delivery, or "" for build-level findings
    message: str


@dataclass(frozen=True)
class _Entry:
    path: str  # posix path relative to the delivery root
    data: bytes


@dataclass
class _FrozenBudget:
    expanded_bytes: int = 0


def _iter_directory(root: Path) -> Iterator[_Entry]:
    root = root.resolve()
    pending = [root]
    count = total = 0
    while pending:
        directory = pending.pop()
        children = []
        with os.scandir(directory) as scan:
            for item in scan:
                count += 1
                if count > _MAX_DELIVERY_ENTRIES:
                    raise ValueError("Delivery entry limit exceeded; inspection incomplete")
                children.append(Path(item.path))
        for file in sorted(children):
            mode = file.lstat().st_mode
            if stat.S_ISLNK(mode):
                # In-root file links are common in frozen distributions. Never
                # traverse a directory link or read beyond the delivery root.
                try:
                    resolved = file.resolve()
                except (OSError, RuntimeError) as exc:
                    raise ValueError(
                        "Unresolvable delivery symlink; inspection incomplete"
                    ) from exc
                if not resolved.is_relative_to(root) or not resolved.is_file():
                    raise ValueError("Unsafe delivery symlink; inspection incomplete")
            elif stat.S_ISDIR(mode):
                pending.append(file)
                continue
            elif not stat.S_ISREG(mode):
                raise ValueError("Special delivery file; inspection incomplete")
            size = file.stat().st_size
            if size > _MAX_ENTRY_BYTES or total + size > _MAX_TOTAL_BYTES:
                raise ValueError("Delivery byte limit exceeded; inspection incomplete")
            with file.open("rb") as stream:
                data = stream.read(min(_MAX_ENTRY_BYTES, _MAX_TOTAL_BYTES - total) + 1)
            total += len(data)
            if len(data) > _MAX_ENTRY_BYTES or total > _MAX_TOTAL_BYTES:
                raise ValueError("Delivery byte limit exceeded; inspection incomplete")
            yield _Entry(file.relative_to(root).as_posix(), data)


def _iter_wheel(wheel: Path) -> Iterator[_Entry]:
    with zipfile.ZipFile(wheel) as archive:
        infos = archive.infolist()
        if len(infos) > _MAX_DELIVERY_ENTRIES:
            raise ValueError("Wheel entry limit exceeded; inspection incomplete")
        names = set()
        total = 0
        for info in infos:
            name = info.filename
            parts = name.rstrip("/").split("/")
            if (
                not name
                or name.startswith("/")
                or PureWindowsPath(name).drive
                or "\\" in name
                or any(p in ("", ".", "..") for p in parts)
                or any(ord(c) < 32 for c in name)
                or name in names
                or stat.S_ISLNK(info.external_attr >> 16)
            ):
                raise ValueError("Unsafe or duplicate wheel path; inspection incomplete")
            names.add(name)
            total += info.file_size
            if info.file_size > _MAX_ENTRY_BYTES or total > _MAX_TOTAL_BYTES:
                raise ValueError("Wheel byte limit exceeded; inspection incomplete")
        for info in sorted(infos, key=lambda i: i.filename):
            if info.is_dir():
                continue
            try:
                with archive.open(info) as stream:
                    data = stream.read(_MAX_ENTRY_BYTES + 1)
            except (RuntimeError, NotImplementedError, zlib.error) as exc:
                raise ValueError("Unreadable wheel member; inspection incomplete") from exc
            if len(data) > _MAX_ENTRY_BYTES:
                raise ValueError("Wheel byte limit exceeded; inspection incomplete")
            yield _Entry(info.filename, data)


def _is_mapping(entry: _Entry) -> bool:
    if not entry.path.endswith(".json") or len(entry.data) > _MAX_JSON_BYTES:
        return False
    try:
        data = json.loads(entry.data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError, RecursionError):
        return False
    return (
        isinstance(data, dict)
        and "pyobfus_version" in data
        and ("global" in data or "modules" in data)
    )


def _is_private_key(entry: _Entry) -> bool:
    if entry.path.endswith(".scrub.key.pem"):
        return True
    # A key *file* starts with its PEM header. Source code that merely mentions
    # the marker (cryptography's ssh.py does) is not a key file; keys embedded in
    # code are --check / credential-scanner territory.
    first_line = entry.data.lstrip()[:200].split(b"\n", 1)[0]
    return first_line.startswith(b"-----BEGIN") and _PEM_PRIVATE_MARKER in first_line


def _load_json(path: Optional[Path]) -> Optional[Dict[str, Any]]:
    if path is None:
        return None
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError("Delivery evidence must be a regular JSON file")
    with path.open("rb") as stream:
        data = stream.read(_MAX_JSON_BYTES + 1)
    if len(data) > _MAX_JSON_BYTES:
        raise ValueError("Delivery evidence JSON exceeds size limit")
    try:
        loaded = json.loads(data)
    except RecursionError as exc:
        raise ValueError("Delivery evidence JSON is too deeply nested") from exc
    if not isinstance(loaded, dict):
        raise ValueError(f"{path.name} is not a JSON object")
    return loaded


def _validate_evidence(
    report: Optional[Dict[str, Any]], manifest: Optional[Dict[str, Any]]
) -> None:
    """Validate consumed shapes without changing the versioned report schema."""

    def records(value: Any, hash_key: str, path_key: str) -> None:
        if not isinstance(value, list):
            raise ValueError("Delivery evidence file records must be a list")
        for record in value:
            if not isinstance(record, dict) or any(
                key in record and not isinstance(record[key], str) for key in (hash_key, path_key)
            ):
                raise ValueError("Invalid delivery evidence file record")

    if manifest is not None:
        records(manifest.get("files", []), "input_sha256", "relative_path")
    if report is not None:
        outputs = report.get("outputs", {})
        transformations = report.get("transformations", {})
        if not isinstance(outputs, dict) or not isinstance(transformations, dict):
            raise ValueError("Invalid delivery build report objects")
        records(outputs.get("files", []), "sha256", "path")
        if not isinstance(report.get("disabled_transforms", []), list):
            raise ValueError("Invalid delivery disabled_transforms list")
        for key in ("l3_skipped_methods", "l3_skipped_nested"):
            value = transformations.get(key, 0)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise ValueError("Invalid delivery transformation count")


def _executable_kind(header: bytes) -> Optional[str]:
    if header.startswith(b"MZ") and len(header) >= 64:
        pe_offset = int.from_bytes(header[60:64], "little")
        if (
            64 <= pe_offset <= len(header) - 4
            and header[pe_offset : pe_offset + 4] == b"PE\x00\x00"
        ):
            return "PE"
    if (
        header.startswith(b"\x7fELF")
        and len(header) >= 16
        and header[4] in (1, 2)
        and header[5] in (1, 2)
    ):
        return "ELF"
    if header[:4] in {
        b"\xfe\xed\xfa\xce",
        b"\xce\xfa\xed\xfe",
        b"\xfe\xed\xfa\xcf",
        b"\xcf\xfa\xed\xfe",
    }:
        return "Mach-O"
    return None


def _bytecode_source_path(path: str) -> Optional[str]:
    item = PurePosixPath(path)
    if ".." in item.parts or item.is_absolute():
        return None
    if item.parent.name == "__pycache__":
        match = _CACHE_PYC.fullmatch(item.name)
        return str(item.parent.parent / f"{match.group(1)}.py") if match else None
    if item.suffix in {".pyc", ".pyo"}:
        return str(item.with_suffix(".py"))
    return None


def _read_delivery_source(target: Path, kind: str, relative: str) -> Optional[bytes]:
    if kind == "wheel":
        with zipfile.ZipFile(target) as archive:
            try:
                with archive.open(relative) as stream:
                    return stream.read(_MAX_SOURCE_COMPARE_BYTES + 1)
            except KeyError:
                return None
    root = target.resolve()
    source = (root / relative).resolve()
    if not source.is_relative_to(root) or not source.is_file():
        return None
    with source.open("rb") as stream:
        return stream.read(_MAX_SOURCE_COMPARE_BYTES + 1)


def _canonical_marshal(data: bytes) -> Optional[bytes]:
    """Expand marshal references using bytes only, never constructing Python objects.

    Only the running interpreter's format is supported. References to unfinished
    containers (cycles), invalid streams and excessive expansion fail closed.
    Reference spans point into one bounded output buffer, avoiding copied trees.
    """
    limit = min(8 * len(data), 16 * 1024 * 1024)
    if not data or len(data) > 16 * 1024 * 1024:
        return None
    output = bytearray()
    refs: List[Optional[Tuple[int, int]]] = []
    position = 0
    work = 0

    def read(size: int) -> bytes:
        nonlocal position
        if size < 0 or size > len(data) - position:
            raise ValueError
        result = data[position : position + size]
        position += size
        return result

    def emit(value: bytes) -> None:
        if len(value) > limit - len(output):
            raise ValueError
        output.extend(value)

    def count() -> int:
        raw = read(4)
        value = int.from_bytes(raw, "little", signed=True)
        if value < 0 or value > min(len(data), 1_000_000):
            raise ValueError
        emit(raw)
        return value

    def walk(depth: int, allow_null: bool = False) -> bool:
        nonlocal work
        work += 1
        if depth > 200 or work > min(len(data), 1_000_000):
            raise ValueError
        tag = read(1)[0]
        kind = chr(tag & 0x7F)
        start = len(output)
        if kind == "r":
            index = int.from_bytes(read(4), "little", signed=True)
            if index < 0 or index >= len(refs) or refs[index] is None:
                raise ValueError
            span = refs[index]
            assert span is not None
            emit(output[span[0] : span[1]])
            return False
        if kind == "0":
            if not allow_null or tag & 0x80:
                raise ValueError
            emit(b"0")
            return True
        # CPython ignores FLAG_REF for these singleton tags. All other supported
        # objects insert/reserve a slot before any child is read. Publish its
        # span only on completion, rejecting recursive/unresolved references.
        slot: Optional[int] = None
        if tag & 0x80 and kind not in "NFTS.":
            slot = len(refs)
            refs.append(None)
        emit(kind.encode("ascii"))
        if kind in "NFTS.":
            pass
        elif kind in "iIgy":
            emit(read({"i": 4, "I": 8, "g": 8, "y": 16}[kind]))
        elif kind == "l":
            raw = read(4)
            emit(raw)
            emit(read(2 * abs(int.from_bytes(raw, "little", signed=True))))
        elif kind in "fx":
            for _ in range(2 if kind == "x" else 1):
                raw = read(1)
                emit(raw)
                emit(read(raw[0]))
        elif kind in "stuaA":
            size = count()
            emit(read(size))
        elif kind in "zZ":
            raw = read(1)
            emit(raw)
            emit(read(raw[0]))
        elif kind in "([<>)":
            if kind == ")":
                raw = read(1)
                emit(raw)
                size = raw[0]
            else:
                size = count()
            for _ in range(size):
                walk(depth + 1)
        elif kind == "{" or (kind == "}" and sys.version_info >= (3, 15)):
            while not walk(depth + 1, allow_null=True):
                walk(depth + 1)
        elif kind == ":" and sys.version_info >= (3, 14):
            for _ in range(3):
                walk(depth + 1)
        elif kind == "c":
            modern = sys.version_info >= (3, 11)
            emit(read(20 if modern else 24))
            for _ in range(8):
                walk(depth + 1)
            emit(read(4))  # firstlineno
            for _ in range(2 if modern else 1):
                walk(depth + 1)
        else:
            raise ValueError
        if slot is not None:
            refs[slot] = (start, len(output))
        return False

    try:
        walk(0)
        if position != len(data):
            return None
        return bytes(output)
    except (ValueError, RecursionError):
        return None


def _inspect_bytecode(
    entry: _Entry, target: Path, kind: str, output_hashes: Dict[str, str]
) -> Tuple[str, str]:
    """Compare bytes with freshly compiled output; never unmarshal delivered data."""
    if len(entry.data) < 16:
        return "unknown", "truncated_header"
    if entry.data[:4] != importlib.util.MAGIC_NUMBER:
        return "unknown", "different_interpreter_or_invalid_magic"
    relative = _bytecode_source_path(entry.path)
    if relative is None:
        return "unknown", "source_path_unresolved"
    source = _read_delivery_source(target, kind, relative)
    if source is None:
        return "unknown", "source_not_in_delivery"
    if len(source) > _MAX_SOURCE_COMPARE_BYTES:
        return "unknown", "source_too_large_for_bounded_comparison"
    filenames = [relative]
    if kind == "directory":
        filenames.insert(0, str((target / relative).resolve()))
    delivered = entry.data[16:]
    canonical_delivered = None
    canonical_attempted = False
    for filename in filenames:
        for optimize in (0, 1, 2):
            try:
                compiled = compile(source, filename, "exec", dont_inherit=True, optimize=optimize)
            except (SyntaxError, ValueError, TypeError, UnicodeError, RecursionError):
                return "unknown", "adjacent_source_not_compilable"
            fresh = marshal.dumps(compiled)
            matches = fresh == delivered
            if not matches:
                if not canonical_attempted:
                    canonical_delivered = _canonical_marshal(delivered)
                    canonical_attempted = True
                if canonical_delivered is not None:
                    canonical_fresh = _canonical_marshal(fresh)
                    matches = canonical_fresh is not None and canonical_fresh == canonical_delivered
            if matches:
                digest = hashlib.sha256(source).hexdigest()
                if digest in output_hashes:
                    return "matched_recorded_output", "exact_bytecode_body_match"
                return "matched_adjacent_source", "source_not_in_build_report"
    return "unknown", "bytecode_body_differs_or_build_path_unknown"


def _frozen_file_result(
    target: Path,
    binary_kind: str,
    report: Optional[Dict[str, Any]],
    manifest: Optional[Dict[str, Any]],
    assets: Optional[SensitiveAssets],
) -> Dict[str, Any]:
    with target.open("rb") as stream:
        archive = _inspect_pyinstaller_carchive(stream, target.stat().st_size, _FrozenBudget())
    if archive is not None:
        return _pyinstaller_file_result(target, binary_kind, report, manifest, archive, assets)
    finding = Finding(
        FROZEN_UNINSPECTED,
        "medium",
        target.name,
        f"{binary_kind} executable detected; embedded code and data were not inspected.",
    )
    return {
        "format": DELIVERY_CHECK_FORMAT,
        "version": DELIVERY_CHECK_VERSION,
        "status": "warn",
        "ai_hint": "Use the packager's archive inspector and keep mapping, keys and original source outside the executable; this result cannot verify embedded contents.",
        "target": {"name": target.name, "kind": "executable", "files": 1},
        "inputs": {"build_report": report is not None, "provenance_manifest": manifest is not None},
        "summary": {
            "python_files": 0,
            "matched_build_outputs": 0,
            "bytecode_files": 0,
            "high": 0,
            "medium": 1,
            "info": 0,
        },
        "findings": [asdict(finding)],
        "inspection": {
            "bytecode": {
                "matched_recorded_output": 0,
                "matched_adjacent_source": 0,
                "unknown": 0,
                "sample": [],
            },
            "frozen_executables": {"found": 1, "inspected": 0},
        },
        "limitations": list(LIMITATIONS),
    }


def _find_last_pattern(stream: BinaryIO, pattern: bytes, size: int) -> int:
    end = size
    chunk_size = 8192
    while end >= len(pattern):
        start = max(end - chunk_size, 0)
        stream.seek(start)
        data = stream.read(end - start)
        offset = data.rfind(pattern)
        if offset >= 0:
            return start + offset
        end = start + len(pattern) - 1
    return -1


def _safe_frozen_name(raw: bytes) -> str:
    try:
        name = raw.rstrip(b"\0").decode("utf-8").replace("\\", "/")
    except UnicodeDecodeError as exc:
        raise ValueError("Invalid PyInstaller member name; inspection incomplete") from exc
    path = PurePosixPath(name)
    if (
        not name
        or name.startswith("/")
        or PureWindowsPath(name).drive
        or any(part in ("", ".", "..") for part in path.parts)
        or any(ord(char) < 32 for char in name)
    ):
        raise ValueError("Unsafe PyInstaller member name; inspection incomplete")
    return name


def _bounded_zlib(data: bytes, expected: int) -> bytes:
    if expected > _MAX_FROZEN_MEMBER_BYTES:
        raise ValueError("PyInstaller member size limit exceeded; inspection incomplete")
    decoder = zlib.decompressobj()
    output = decoder.decompress(data, _MAX_FROZEN_MEMBER_BYTES + 1)
    if len(output) > _MAX_FROZEN_MEMBER_BYTES or not decoder.eof or decoder.unused_data:
        raise ValueError("Invalid or oversized PyInstaller member; inspection incomplete")
    output += decoder.flush(_MAX_FROZEN_MEMBER_BYTES + 1 - len(output))
    if len(output) != expected:
        raise ValueError("PyInstaller member length mismatch; inspection incomplete")
    return output


def _inspect_pyinstaller_carchive(
    stream: BinaryIO, size: int, budget: _FrozenBudget
) -> Optional[Dict[str, Any]]:
    """Read a bounded CArchive, sharing the expanded-byte budget across a scan."""
    cookie_offset = _find_last_pattern(stream, _PYINSTALLER_COOKIE_MAGIC, size)
    if cookie_offset < 0:
        return None
    if size > _MAX_ENTRY_BYTES:
        raise ValueError("Frozen executable byte limit exceeded; inspection incomplete")
    stream.seek(cookie_offset)
    cookie = stream.read(_PYINSTALLER_COOKIE.size)
    if len(cookie) != _PYINSTALLER_COOKIE.size:
        raise ValueError("Truncated PyInstaller cookie; inspection incomplete")
    magic, archive_length, toc_offset, toc_length, _, library = _PYINSTALLER_COOKIE.unpack(cookie)
    archive_end = cookie_offset + _PYINSTALLER_COOKIE.size
    archive_start = archive_end - archive_length
    toc_start = archive_start + toc_offset
    if (
        magic != _PYINSTALLER_COOKIE_MAGIC
        or not library.rstrip(b"\0")
        or archive_start < 0
        or archive_end > size
        or toc_length > _MAX_FROZEN_TOC_BYTES
        or toc_start < archive_start
        or toc_start + toc_length > cookie_offset
    ):
        raise ValueError("Invalid PyInstaller archive bounds; inspection incomplete")
    stream.seek(toc_start)
    toc = stream.read(toc_length)
    if len(toc) != toc_length:
        raise ValueError("Truncated PyInstaller TOC; inspection incomplete")

    position = 0
    names = set()
    entries: List[_Entry] = []
    unknown = 0
    toc_entries = 0
    while position < len(toc):
        toc_entries += 1
        if toc_entries > _MAX_DELIVERY_ENTRIES or position + _PYINSTALLER_TOC_ENTRY.size > len(toc):
            raise ValueError("Invalid PyInstaller TOC; inspection incomplete")
        header = _PYINSTALLER_TOC_ENTRY.unpack_from(toc, position)
        entry_length, offset, length, unpacked_length, compressed, raw_type = header
        if (
            entry_length < _PYINSTALLER_TOC_ENTRY.size + 1
            or position + entry_length > len(toc)
            or compressed not in (0, 1)
            or offset + length > toc_start - archive_start
            or length > _MAX_FROZEN_MEMBER_BYTES
        ):
            raise ValueError("Invalid PyInstaller member bounds; inspection incomplete")
        typecode = raw_type.decode("ascii", errors="strict")
        raw_name = toc[position + _PYINSTALLER_TOC_ENTRY.size : position + entry_length]
        if typecode == "o":
            try:
                name = raw_name.rstrip(b"\0").decode("utf-8")
            except UnicodeDecodeError as exc:
                raise ValueError("Invalid PyInstaller option name; inspection incomplete") from exc
            if any(ord(char) < 32 or 127 <= ord(char) <= 159 for char in name):
                raise ValueError("Invalid PyInstaller option name; inspection incomplete")
        else:
            name = _safe_frozen_name(raw_name)
        position += entry_length
        if typecode != "o":
            if name in names:
                raise ValueError("Duplicate PyInstaller member; inspection incomplete")
            names.add(name)
        elif length == 0:
            # Runtime options are metadata, not payload paths or members.
            continue
        if budget.expanded_bytes + unpacked_length > _MAX_FROZEN_TOTAL_BYTES:
            raise ValueError("PyInstaller total size limit exceeded; inspection incomplete")
        stream.seek(archive_start + offset)
        data = stream.read(length)
        if len(data) != length:
            raise ValueError("Truncated PyInstaller member; inspection incomplete")
        if compressed:
            data = _bounded_zlib(data, unpacked_length)
        elif len(data) != unpacked_length:
            raise ValueError("PyInstaller member length mismatch; inspection incomplete")
        budget.expanded_bytes += len(data)
        entries.append(_Entry(name, data))
        if typecode not in {"x", "b", "d", "n", "l"}:
            unknown += 1
    if position != len(toc):
        raise ValueError("Invalid PyInstaller TOC length; inspection incomplete")
    return {"entries": entries, "unknown": unknown}


def _is_unprotected_original(
    digest: str, input_hashes: Dict[str, str], output_hashes: Dict[str, str]
) -> bool:
    return digest in input_hashes and digest not in output_hashes


def _output_hashes(report: Optional[Dict[str, Any]]) -> Dict[str, str]:
    """Build-output digests; an output identical to its input is not a leak."""
    hashes: Dict[str, str] = {}
    if report is not None:
        for record in report.get("outputs", {}).get("files", []):
            if isinstance(record, dict) and record.get("sha256"):
                hashes[record["sha256"]] = str(record.get("path", ""))
    return hashes


def _check_asset(assets: SensitiveAssets, digest: str, path: str, findings: List[Finding]) -> None:
    assets.checked_entries += 1
    if digest in assets.by_digest:
        assets.matched += 1
        findings.append(
            Finding(
                "delivery.sensitive_asset",
                "high",
                path,
                f"Exact copy of declared asset {assets.by_digest[digest]}.",
            )
        )
    if digest == assets.manifest_digest:
        findings.append(
            Finding(
                "delivery.sensitive_assets_manifest",
                "medium",
                path,
                "The sensitive-assets manifest itself is inside the delivery; keep it outside the release tree.",
            )
        )


def _check_frozen_members(
    entries: List[_Entry],
    input_hashes: Dict[str, str],
    path_prefix: str = "",
    output_hashes: Optional[Dict[str, str]] = None,
    assets: Optional[SensitiveAssets] = None,
) -> List[Finding]:
    """Apply the same leak checks to standalone and directory CArchive members."""
    findings: List[Finding] = []
    for entry in entries:
        path = path_prefix + entry.path
        digest = hashlib.sha256(entry.data).hexdigest()
        if assets is not None:
            _check_asset(assets, digest, path, findings)
        if _is_mapping(entry):
            findings.append(
                Finding(
                    MAPPING_FILE,
                    "high",
                    path,
                    "pyobfus mapping file embedded in the executable.",
                )
            )
        elif _is_private_key(entry):
            findings.append(
                Finding(PRIVATE_KEY, "high", path, "Private key embedded in the executable.")
            )
        elif entry.data.strip() and _is_unprotected_original(
            digest, input_hashes, output_hashes or {}
        ):
            findings.append(
                Finding(
                    ORIGINAL_SOURCE,
                    "high",
                    path,
                    "Byte-identical to an original source file embedded in the executable.",
                )
            )
    return findings


def _pyinstaller_file_result(
    target: Path,
    binary_kind: str,
    report: Optional[Dict[str, Any]],
    manifest: Optional[Dict[str, Any]],
    archive: Dict[str, Any],
    assets: Optional[SensitiveAssets],
) -> Dict[str, Any]:
    input_hashes: Dict[str, str] = {}
    if manifest is not None:
        for record in manifest.get("files", []):
            if isinstance(record, dict) and record.get("input_sha256"):
                input_hashes[record["input_sha256"]] = str(record.get("relative_path", ""))
    findings = _check_frozen_members(
        archive["entries"], input_hashes, output_hashes=_output_hashes(report), assets=assets
    )
    unknown = int(archive["unknown"])
    if unknown:
        findings.append(
            Finding(
                FROZEN_UNINSPECTED,
                "medium",
                target.name,
                f"PyInstaller CArchive top-level members were checked, but {unknown} code, embedded archive or unrecognised member(s) remain uninspected.",
            )
        )
    counts = {severity: 0 for severity in ("high", "medium", "info")}
    for finding in findings:
        counts[finding.severity] += 1
    status, hint = _status_and_hint(counts, report is not None, manifest is not None)
    return {
        "format": DELIVERY_CHECK_FORMAT,
        "version": DELIVERY_CHECK_VERSION,
        "status": status,
        "ai_hint": hint,
        "target": {"name": target.name, "kind": "executable", "files": 1},
        "inputs": {
            "build_report": report is not None,
            "provenance_manifest": manifest is not None,
        },
        "summary": {
            "python_files": 0,
            "matched_build_outputs": 0,
            "bytecode_files": 0,
            **counts,
        },
        "findings": [asdict(finding) for finding in findings],
        "inspection": {
            "bytecode": {
                "matched_recorded_output": 0,
                "matched_adjacent_source": 0,
                "unknown": 0,
                "sample": [],
            },
            "frozen_executables": {
                "found": 1,
                "inspected": 1,
                "format": "pyinstaller-carchive",
                "members_checked": len(archive["entries"]) - unknown,
                "members_total": len(archive["entries"]),
                "unknown_members": unknown,
            },
        },
        "limitations": list(LIMITATIONS),
    }


def check_delivery(
    target: Path,
    *,
    build_report: Optional[Path] = None,
    provenance_manifest: Optional[Path] = None,
    sensitive_assets_manifest: Optional[Path] = None,
) -> Dict[str, Any]:
    """Return the delivery-check result as a JSON-serialisable dict."""
    assets = (
        SensitiveAssets.load(sensitive_assets_manifest)
        if sensitive_assets_manifest is not None
        else None
    )
    result = _inspect_delivery(target, build_report, provenance_manifest, assets)
    if assets is not None:
        result["inputs"]["sensitive_assets_manifest"] = True
        result["summary"]["sensitive_assets"] = {
            "declared": len(assets.by_digest),
            "matched": assets.matched,
            "checked_entries": assets.checked_entries,
        }
    return result


def _inspect_delivery(
    target: Path,
    build_report: Optional[Path],
    provenance_manifest: Optional[Path],
    assets: Optional[SensitiveAssets],
) -> Dict[str, Any]:
    report = _load_json(build_report)
    manifest = _load_json(provenance_manifest)
    _validate_evidence(report, manifest)
    if target.is_file() and target.suffix != ".whl":
        with target.open("rb") as stream:
            binary_kind = _executable_kind(stream.read(4096))
        if binary_kind is None:
            raise ValueError(f"{target.name}: expected a directory, .whl or executable file")
        return _frozen_file_result(
            target,
            binary_kind,
            report,
            manifest,
            assets,
        )
    kind = "wheel" if target.is_file() and target.suffix == ".whl" else "directory"
    if kind == "directory" and not target.is_dir():
        raise ValueError(f"{target.name}: expected a directory, .whl or executable file")
    entries = _iter_wheel(target) if kind == "wheel" else _iter_directory(target)

    input_hashes: Dict[str, str] = {}
    if manifest is not None:
        for record in manifest.get("files", []):
            if isinstance(record, dict) and record.get("input_sha256"):
                input_hashes[record["input_sha256"]] = str(record.get("relative_path", ""))
    output_hashes = _output_hashes(report)

    findings: List[Finding] = []
    seen_outputs: set = set()
    python_files = 0
    matched_outputs = 0
    bytecode: List[_Entry] = []
    frozen: List[Tuple[str, str]] = []
    frozen_inspection: Dict[str, Any] = {"found": 0, "inspected": 0}
    frozen_budget = _FrozenBudget()
    first_frozen_gap = ""
    file_count = 0
    l3_manifest: Optional[Dict[str, Any]] = None
    observed: Dict[str, Tuple[str, bytes]] = {}
    for entry in entries:
        file_count += 1
        if kind == "directory" and "/" not in entry.path:
            binary_kind = _executable_kind(entry.data[:4096])
            if binary_kind and not entry.path.endswith((".so", ".dll", ".dylib")):
                frozen.append((entry.path, binary_kind))
                frozen_inspection["found"] += 1
                # Bound attempts too: non-PyInstaller executables must not
                # permit an unbounded number of archive-reader calls.
                if len(frozen) <= _MAX_FROZEN_EXECUTABLES:
                    archive = _inspect_pyinstaller_carchive(
                        io.BytesIO(entry.data), len(entry.data), frozen_budget
                    )
                    if archive is not None:
                        findings.extend(
                            _check_frozen_members(
                                archive["entries"],
                                input_hashes,
                                entry.path + "!",
                                output_hashes,
                                assets,
                            )
                        )
                        frozen_inspection["inspected"] += 1
                        frozen_inspection["format"] = "pyinstaller-carchive"
                        unknown = archive["unknown"]
                        for key, count in (
                            ("members_total", len(archive["entries"])),
                            ("members_checked", len(archive["entries"]) - unknown),
                            ("unknown_members", unknown),
                        ):
                            frozen_inspection[key] = frozen_inspection.get(key, 0) + count
                        if unknown and not first_frozen_gap:
                            first_frozen_gap = entry.path
                    elif not first_frozen_gap:
                        first_frozen_gap = entry.path
                elif not first_frozen_gap:
                    first_frozen_gap = entry.path
        metadata = kind == "wheel" and entry.path.endswith(_WHEEL_METADATA_SUFFIXES)
        if metadata and assets is None:
            continue
        digest = hashlib.sha256(entry.data).hexdigest()
        if assets is not None:
            _check_asset(assets, digest, entry.path, findings)
        if metadata:
            continue
        if entry.path == ".pyobfus-release.json":
            try:
                decoded = json.loads(entry.data)
                if not isinstance(decoded, dict):
                    raise ValueError("Release manifest must be an object")
                l3_manifest = decoded
            except (ValueError, UnicodeDecodeError, RecursionError):
                findings.append(
                    Finding(
                        L3_BUILD_MISMATCH, "high", entry.path, "Unreadable L3 release manifest."
                    )
                )
            continue
        if entry.path.endswith(".py"):
            observed[entry.path] = (digest, entry.data[:2048])
        if _is_mapping(entry):
            findings.append(
                Finding(
                    MAPPING_FILE,
                    "high",
                    entry.path,
                    "pyobfus mapping file: it restores every original name. Keep it out of "
                    "the delivery.",
                )
            )
            continue
        if _is_private_key(entry):
            findings.append(
                Finding(
                    PRIVATE_KEY,
                    "high",
                    entry.path,
                    "Private key (for example the --scrub-traceback key). Remove it and keep "
                    "it with your private build records.",
                )
            )
            continue
        # A build output can equal its input (nothing to rename, marker off);
        # that is a protected-as-built file, not a leaked original.
        if entry.data.strip() and _is_unprotected_original(digest, input_hashes, output_hashes):
            findings.append(
                Finding(
                    ORIGINAL_SOURCE,
                    "high",
                    entry.path,
                    "Byte-identical to an original source file of this build "
                    f"({input_hashes[digest]}).",
                )
            )
            continue
        if entry.path.endswith((".pyc", ".pyo")):
            bytecode.append(entry)
            continue
        if entry.path.endswith(".py"):
            python_files += 1
            if digest in output_hashes:
                matched_outputs += 1
                seen_outputs.add(digest)
            elif report is not None:
                findings.append(
                    Finding(
                        UNRECORDED_PYTHON,
                        "medium",
                        entry.path,
                        "Python file that this build report does not list as an output: "
                        "unprotected, modified after the build, or from another build.",
                    )
                )

    needs_l3 = (report is not None and isinstance(report.get("opacity"), dict)) or any(
        any(line.startswith(b"# pyobfus:l3-build ") for line in header.splitlines())
        for _, header in observed.values()
    )
    l3_sources_present = any(
        any(line.startswith(b"# pyobfus:l3-build ") for line in header.splitlines())
        for _, header in observed.values()
    )
    if l3_manifest is None and needs_l3 and not l3_sources_present and frozen:
        # A frozen delivery compiles the L3 release into executable payloads,
        # so its completion manifest and source files cannot be present here.
        # That is unverifiable, not a mismatch; never report it as clean.
        findings.append(
            Finding(
                L3_UNVERIFIED_FROZEN,
                "medium",
                "",
                "The build report describes an L3 build, but the delivery holds frozen "
                "executables and no L3 release files; L3 completeness could not be verified.",
            )
        )
    elif l3_manifest is not None or needs_l3:
        try:
            if l3_manifest is None:
                raise ValueError("L3 release completion manifest is missing")
            build_id = l3_manifest["build_id"]
            if (
                l3_manifest.get("format") != "pyobfus-l3-release"
                or l3_manifest.get("version") != 1
                or l3_manifest.get("state") != "completed"
                or not isinstance(build_id, str)
                or not build_id
            ):
                raise ValueError("L3 release completion identity is invalid")
            if (
                report is not None
                and needs_l3
                and (report["build_id"] != build_id or report["opacity"]["build_id"] != build_id)
            ):
                raise ValueError("L3 build report and delivery identities differ")
            records = l3_manifest["files"]
            expected = {r["path"]: r["sha256"] for r in records}
            if len(expected) != len(records) or set(expected) != set(observed):
                raise ValueError("L3 release contains missing, duplicate or unrecorded files")
            marker = f"# pyobfus:l3-build {build_id}".encode("ascii")
            for path, (digest, header) in observed.items():
                if digest != expected[path] or marker not in header.splitlines():
                    raise ValueError("L3 delivery contains modified or mixed-build files")
            if report is not None and needs_l3:
                recorded = {r["path"]: r["sha256"] for r in report["outputs"]["files"]}
                if recorded != expected:
                    raise ValueError("L3 build report and release file digests differ")
        except (KeyError, TypeError, ValueError, UnicodeError):
            findings.append(
                Finding(
                    L3_BUILD_MISMATCH,
                    "high",
                    ".pyobfus-release.json",
                    "L3 completion identity, file membership or content digests do not match. "
                    "Rebuild and deliver one complete application; labels are not signatures.",
                )
            )

    if bytecode:
        findings.append(
            Finding(
                BYTECODE_PRESENT,
                "info",
                bytecode[0].path,
                f"{len(bytecode)} bytecode file(s). Bytecode decompiles to readable source; "
                "see inspection coverage for the bounded source comparison.",
            )
        )
    bytecode_inspection: Dict[str, Any] = {
        "matched_recorded_output": 0,
        "matched_adjacent_source": 0,
        "unknown": 0,
        "sample": [],
    }
    first_unknown = ""
    for index, entry in enumerate(bytecode):
        status, reason = (
            _inspect_bytecode(entry, target, kind, output_hashes)
            if index < _MAX_BYTECODE_COMPARE
            else ("unknown", "comparison_limit_reached")
        )
        bytecode_inspection[status] += 1
        if status == "unknown" and not first_unknown:
            first_unknown = entry.path
        if len(bytecode_inspection["sample"]) < 10:
            bytecode_inspection["sample"].append(
                {"path": entry.path, "status": status, "reason": reason}
            )
    if bytecode_inspection["unknown"]:
        findings.append(
            Finding(
                BYTECODE_ORIGIN_UNKNOWN,
                "medium",
                first_unknown,
                f"Origin of {bytecode_inspection['unknown']} bytecode file(s) could not be confirmed; inspect the packaging inputs and embedded payloads.",
            )
        )
    uninspected = len(frozen) - frozen_inspection["inspected"]
    unknown_members = frozen_inspection.get("unknown_members", 0)
    if uninspected or unknown_members:
        findings.append(
            Finding(
                FROZEN_UNINSPECTED,
                "medium",
                first_frozen_gap,
                f"{len(frozen)} top-level executable(s) found; {frozen_inspection['inspected']} PyInstaller CArchive(s) inspected, {uninspected} executable(s) uninspected; {unknown_members} code, embedded archive or unrecognised member(s) remain uninspected.",
            )
        )

    if report is not None:
        for digest, path in sorted(output_hashes.items(), key=lambda item: item[1]):
            if digest not in seen_outputs:
                findings.append(
                    Finding(
                        MISSING_OUTPUT,
                        "info",
                        path,
                        "Listed as a build output but not found in the delivery with the same "
                        "content.",
                    )
                )
        skipped = [
            str(item.get("transform"))
            for item in report.get("disabled_transforms", [])
            if isinstance(item, dict)
        ]
        if skipped:
            findings.append(
                Finding(
                    FUSION_SKIPPED,
                    "medium",
                    "",
                    "The build report says these requested options did not run: "
                    + ", ".join(skipped)
                    + ".",
                )
            )
        transformations = report.get("transformations", {})
        partial = sum(
            int(transformations.get(key, 0) or 0)
            for key in ("l3_skipped_methods", "l3_skipped_nested")
        )
        if partial:
            findings.append(
                Finding(
                    L3_PARTIAL,
                    "medium",
                    "",
                    f"{partial} function(s) matched by opacity rules were not encrypted "
                    "(methods or nested functions).",
                )
            )

    counts = {severity: 0 for severity in ("high", "medium", "info")}
    for finding in findings:
        counts[finding.severity] += 1
    status, hint = _status_and_hint(counts, report is not None, manifest is not None)
    return {
        "format": DELIVERY_CHECK_FORMAT,
        "version": DELIVERY_CHECK_VERSION,
        "status": status,
        "ai_hint": hint,
        "target": {"name": target.name, "kind": kind, "files": file_count},
        "inputs": {
            "build_report": report is not None,
            "provenance_manifest": manifest is not None,
        },
        "summary": {
            "python_files": python_files,
            "matched_build_outputs": matched_outputs,
            "bytecode_files": len(bytecode),
            **counts,
        },
        "findings": [asdict(finding) for finding in findings],
        "inspection": {
            "bytecode": bytecode_inspection,
            "frozen_executables": frozen_inspection,
        },
        "limitations": list(LIMITATIONS),
    }


def _status_and_hint(
    counts: Dict[str, int], has_report: bool, has_manifest: bool
) -> Tuple[str, str]:
    if counts["high"]:
        return (
            "fail",
            "Remove the high-severity files from the delivery before shipping, then rerun.",
        )
    missing = []
    if not has_report:
        missing.append("--build-report")
    if not has_manifest:
        missing.append("--provenance-manifest")
    extra = (
        " Pass " + " and ".join(missing) + " from the build to also check outputs and originals."
        if missing
        else ""
    )
    if counts["medium"]:
        return "warn", "Review the medium findings; they may be intended." + extra
    return "ok", "No known delivery mistakes found (not a security guarantee)." + extra


def format_text(result: Dict[str, Any]) -> str:
    """Human-readable summary; paths only, never file contents."""
    target = result["target"]
    lines = [
        f"Delivery check: {target['name']} ({target['kind']}, {target['files']} files)",
        f"Status: {result['status'].upper()}",
    ]
    for finding in result["findings"]:
        where = f" {finding['path']}" if finding["path"] else ""
        lines.append(f"  [{finding['severity']}] {finding['code']}{where}: {finding['message']}")
    assets = result["summary"].get("sensitive_assets")
    if assets is not None and not assets["matched"]:
        inspection = result["inspection"]
        frozen = inspection["frozen_executables"]
        unknown = (
            inspection["bytecode"]["unknown"]
            + frozen["found"]
            - frozen["inspected"]
            + frozen.get("unknown_members", 0)
        )
        line = f"Sensitive assets: no exact copy found among {assets['checked_entries']} entries compared byte-for-byte."
        if unknown:
            line += f" {unknown} opaque location(s) could not be inspected inside."
        lines.append(line)
    lines.append(f"Next: {result['ai_hint']}")
    lines.append("Limits: " + " ".join(result["limitations"]))
    return "\n".join(lines)
