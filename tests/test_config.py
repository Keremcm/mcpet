import json
from rizelikebap import config


def _load(tmp_path, monkeypatch, data):
    p = tmp_path / "c.json"
    p.write_text(data if isinstance(data, str) else json.dumps(data))
    monkeypatch.setattr(config, "_path", lambda: p)
    return config.load()


def test_defaults_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "_path", lambda: tmp_path / "none.json")
    assert config.load() == config.DEFAULTS


def test_clamp(tmp_path, monkeypatch):
    c = _load(tmp_path, monkeypatch, {"scale": 99, "speed": 0, "fps": 500, "idle_fps": 900})
    assert c == {"scale": 16, "speed": 0.1, "fps": 120, "idle_fps": 120}


def test_bad_types(tmp_path, monkeypatch):
    c = _load(tmp_path, monkeypatch, {"scale": "x", "speed": True, "fps": None, "idle_fps": 2.5})
    assert c == config.DEFAULTS
    assert _load(tmp_path, monkeypatch, "[1]") == config.DEFAULTS


def test_idle_le_fps(tmp_path, monkeypatch):
    c = _load(tmp_path, monkeypatch, {"fps": 10, "idle_fps": 1})
    assert c["fps"] == 10 and c["idle_fps"] == 5
