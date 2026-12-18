import json
from pathlib import Path

DEFAULTS = {"scale": 4, "speed": 1.0, "fps": 60, "idle_fps": 20}


def _path() -> Path:
    try:
        from PyQt6.QtCore import QStandardPaths
        base = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.AppConfigLocation)
        if base:
            return Path(base) / "rizelikebap" / "config.json"
    except ImportError:
        pass
    return Path.home() / ".config" / "rizelikebap" / "config.json"


def _num(v, kind, lo, hi, default):
    # bool is an int subclass; reject it explicitly
    if isinstance(v, bool) or not isinstance(v, (int, float)) or v != v:
        return default
    if kind is int and isinstance(v, float) and not v.is_integer():
        return default
    return min(max(kind(v), lo), hi)


def load() -> dict:
    cfg = dict(DEFAULTS)
    try:
        data = json.loads(_path().read_text())
    except (OSError, ValueError, TypeError):
        return cfg
    if not isinstance(data, dict):
        return cfg
    d = DEFAULTS
    cfg["scale"] = _num(data.get("scale"), int, 1, 16, d["scale"])
    cfg["speed"] = _num(data.get("speed"), float, 0.1, 5.0, d["speed"])
    cfg["fps"] = _num(data.get("fps"), int, 10, 120, d["fps"])
    cfg["idle_fps"] = _num(data.get("idle_fps"), int, 5, cfg["fps"], min(d["idle_fps"], cfg["fps"]))
    return cfg
