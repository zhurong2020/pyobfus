"""Wheel smoke test for the 3.15t compatibility lane."""

import os
import subprocess
import sys
import sysconfig

import pytest


@pytest.mark.skipif(
    sys.version_info[:2] != (3, 15) or not sysconfig.get_config_var("Py_GIL_DISABLED"),
    reason="requires a free-threaded CPython 3.15 interpreter",
)
def test_315t_wheel_build_and_debug(tmp_path):
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            r"""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import runpy
import sys

import cffi
from click.testing import CliRunner
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from pyobfus.cli import main
from pyobfus.core.mapping import ObfuscationMapping
from pyobfus_runtime import provided_key, set_key_provider

assert not sys._is_gil_enabled()
cffi.FFI()
AESGCM.generate_key(bit_length=256)
assert not sys._is_gil_enabled()
source = Path("app.py")
source.write_text("def calculate():\n    return 6 * 7\nprint(calculate())\n")
runner = CliRunner()
build = runner.invoke(main, [
    "app.py", "-o", "protected.py", "--save-mapping", "app.json", "--trace-marker"
])
assert build.exit_code == 0, build.output
runpy.run_path("protected.py", run_name="__main__")
mapping = ObfuscationMapping.load("app.json")
name = mapping.modules["app"]["calculate"]
trace = f"# pyobfus:obfuscated id={mapping.marker_id()}\n{name}\n"
restored = runner.invoke(
    main, ["--unmap", "--trace", "-", "--mapping-dir", ".", "--json"], input=trace
)
assert restored.exit_code == 0, restored.output
assert json.loads(restored.output)["unmapped_trace"].endswith("calculate\n"), restored.output

key = b"x" * 32
def provider():
    raise RuntimeError("synthetic provider failure")

set_key_provider(provider)
try:
    provided_key("PYOBFUS_SMOKE_KEY")
except RuntimeError:
    pass
else:
    raise AssertionError("provider failure was not reported")
set_key_provider(lambda: key)
try:
    with ThreadPoolExecutor(max_workers=4) as pool:
        assert all(
            value == key for value in pool.map(provided_key, ["PYOBFUS_SMOKE_KEY"] * 32)
        )
finally:
    set_key_provider(None)
assert not sys._is_gil_enabled()
""",
        ],
        cwd=tmp_path,
        env=dict(os.environ, HOME=str(tmp_path), USERPROFILE=str(tmp_path)),
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.strip() == "42"
