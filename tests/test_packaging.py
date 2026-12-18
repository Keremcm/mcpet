import configparser
import os
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _ini(path):
    cp = configparser.ConfigParser(interpolation=None, strict=False)
    cp.optionxform = str
    cp.read(path)
    return cp


def test_unit():
    u = _ini(ROOT / "packaging/rizelikebap.service")
    assert u["Unit"]["PartOf"] == "graphical-session.target"
    assert u["Service"]["Restart"] == "on-failure"
    assert u["Service"]["ExecStart"].endswith("/.local/bin/rizelikebap")
    assert u["Install"]["WantedBy"] == "graphical-session.target"


def test_desktop():
    d = _ini(ROOT / "packaging/rizelikebap.desktop")["Desktop Entry"]
    assert d["Exec"] == "rizelikebap" and d["NoDisplay"] == "true"
    assert d["X-GNOME-Autostart-enabled"] == "true"


def test_pyproject():
    p = tomllib.loads((ROOT / "pyproject.toml").read_text())
    assert p["project"]["scripts"]["rizelikebap"] == "rizelikebap.app:main"
    assert p["tool"]["setuptools"]["packages"] == ["rizelikebap"]


@pytest.mark.skipif(sys.platform == "win32", reason="Linux-only: runs install.sh")
def test_dry_run_writes_nothing(tmp_path):
    env = {**os.environ, "HOME": str(tmp_path), "XDG_CONFIG_HOME": str(tmp_path / "cfg")}
    for s, extra in (("install.sh", []), ("install.sh", ["--autostart-only"]), ("uninstall.sh", [])):
        f = ROOT / s
        assert os.access(f, os.X_OK)
        r = subprocess.run([str(f), "--dry-run", *extra], env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        assert "+ " in r.stdout
    assert list(tmp_path.iterdir()) == []
