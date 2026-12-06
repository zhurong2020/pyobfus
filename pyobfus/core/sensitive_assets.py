"""Private, bounded exact-copy evidence for delivery checks."""

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

_MAX_BYTES = 1024 * 1024
_EMPTY_DIGEST = hashlib.sha256(b"").hexdigest()


def _unique_object(pairs: List[Tuple[str, Any]]) -> Optional[Dict[str, Any]]:
    # Preserve ambiguous objects as invalid so validation can report the item index.
    obj = dict(pairs)
    return obj if len(obj) == len(pairs) else None


class SensitiveAssetsManifestError(ValueError):
    ai_hint = (
        'Fix the sensitive-assets manifest: JSON object with format "pyobfus-sensitive-assets", '
        "version 1 and assets of {id, sha256}."
    )


@dataclass
class SensitiveAssets:
    by_digest: Dict[str, str]
    manifest_digest: str
    checked_entries: int = 0
    matched: int = 0

    @classmethod
    def load(cls, path: Path) -> "SensitiveAssets":
        try:
            if not path.is_file():
                raise SensitiveAssetsManifestError(
                    "Sensitive-assets manifest must be a readable regular file"
                )
            with path.open("rb") as stream:
                raw = stream.read(_MAX_BYTES + 1)
        except OSError:
            raise SensitiveAssetsManifestError("Cannot read sensitive-assets manifest") from None
        if len(raw) > _MAX_BYTES:
            raise SensitiveAssetsManifestError("Sensitive-assets manifest exceeds 1 MiB")
        try:
            doc = json.loads(raw, object_pairs_hook=_unique_object)
        except (ValueError, RecursionError):
            raise SensitiveAssetsManifestError("Invalid sensitive-assets manifest JSON") from None
        if not isinstance(doc, dict) or doc.keys() != {"format", "version", "assets"}:
            raise SensitiveAssetsManifestError(
                "Sensitive-assets manifest requires exactly format, version and assets"
            )
        if doc["format"] != "pyobfus-sensitive-assets":
            raise SensitiveAssetsManifestError("Invalid sensitive-assets manifest format")
        if type(doc["version"]) is not int or doc["version"] != 1:
            raise SensitiveAssetsManifestError("Unsupported sensitive-assets manifest version")
        assets = doc["assets"]
        if not isinstance(assets, list) or not 1 <= len(assets) <= 10000:
            raise SensitiveAssetsManifestError(
                "Sensitive-assets manifest requires 1 to 10000 assets"
            )
        by_digest = {}
        ids = set()
        for index, item in enumerate(assets):
            prefix = f"Sensitive-assets manifest item {index}"
            if not isinstance(item, dict) or item.keys() != {"id", "sha256"}:
                raise SensitiveAssetsManifestError(f"{prefix} requires exactly id and sha256")
            identifier, digest = item["id"], item["sha256"]
            if not isinstance(identifier, str) or not re.fullmatch(
                "[A-Za-z0-9][A-Za-z0-9._-]{0,63}", identifier
            ):
                raise SensitiveAssetsManifestError(f"{prefix} has an invalid id")
            if identifier in ids:
                raise SensitiveAssetsManifestError(f"{prefix} has a duplicate id")
            if not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
                raise SensitiveAssetsManifestError(f"{prefix} requires a lowercase SHA-256")
            if digest == _EMPTY_DIGEST:
                raise SensitiveAssetsManifestError(f"{prefix} declares the empty-file SHA-256")
            if digest in by_digest:
                raise SensitiveAssetsManifestError(f"{prefix} has a duplicate SHA-256")
            ids.add(identifier)
            by_digest[digest] = identifier
        return cls(by_digest, hashlib.sha256(raw).hexdigest())
