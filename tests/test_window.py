import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtCore import Qt  # noqa: E402
from PyQt6.QtWidgets import QApplication  # noqa: E402

from rizelikebap.window import RizeliKebapWindow  # noqa: E402


def test_smoke_300_ticks():
    app = QApplication.instance() or QApplication([])
    w = RizeliKebapWindow(app)
    seen = set()
    for i in range(300):
        if i % 50 == 0:
            w.sm.force(['walk', 'slide', 'fall', 'react', 'dragged', 'sit'][i // 50])
            seen.add(w.sm.state.name)  # fall from the floor lands within one tick
        w.tick(1 / 60)
        seen.add(w.sm.state.name)
    for _ in range(3000):  # free-run to cover random transitions
        w.tick(1 / 30)
        seen.add(w.sm.state.name)
    assert {'walk', 'fall', 'react', 'sit'} <= seen
    b = w.ctx.bounds
    assert b.left - 1 <= w.x() <= b.right


_APP = QApplication.instance() or QApplication([])  # keep a reference alive


def _win():
    return RizeliKebapWindow(_APP)


def test_paint_has_pixels():
    w = _win()
    w.tick(1 / 60)
    img = w.grab().toImage()
    assert any(img.pixelColor(x, y).alpha() > 0
               for x in range(0, img.width(), 3) for y in range(0, img.height(), 3))


def test_throw_flies():
    import time
    from PyQt6.QtCore import QEvent, QPointF
    from PyQt6.QtGui import QMouseEvent
    w = _win()
    w.sm.force('idle')
    w.ctx.body.y = w.ctx.bounds.top + 100  # high above the floor
    w.ctx.body.x = w.ctx.bounds.left + 300
    x0 = w.ctx.body.x
    w.sm.force('dragged')
    w._dragging, w._press = True, (None, None)
    t = time.monotonic()
    w._samples.extend([(t - 0.09, x0 - 50, w.ctx.body.y), (t, x0, w.ctx.body.y)])
    ev = QMouseEvent(QEvent.Type.MouseButtonRelease, QPointF(), QPointF(), Qt.MouseButton.LeftButton,
                     Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier)
    w.mouseReleaseEvent(ev)
    assert w.sm.state.name == 'fall' and w.ctx.body.vx > 0
    n = 0
    while w.sm.state.name == 'fall' and n < 600:
        w.tick(1 / 60)
        n += 1
    assert n * (1 / 60) > 0.2 and w.ctx.body.x > x0
    assert w.ctx.body.x - x0 < 900  # throw is scaled down (about half range)


def test_throw_velocity_scaled():
    from rizelikebap.physics import throw_velocity
    vx, _ = throw_velocity([(0.0, 0, 0), (0.09, 100, 0)])
    assert 0 < vx < 1400


def test_slide_upright():
    w = _win()
    w.ctx.surface, w.ctx.facing = 'wall_right', 1
    w.sm.force('slide')
    w._refresh()
    assert w.ctx.surface == 'wall_right' or w.sm.state.name != 'slide'
    assert w.width() < w.height() * 2 and w._img.width() == w._img.width()
    from rizelikebap import sprite
    ref = sprite.get_frame('slide', 0, w.ctx.facing, (0, 0), w.cfg["scale"], w.devicePixelRatioF())
    if w.sm.state.name == 'slide':
        assert w._img.size() == ref.size()  # not rotated (rotation would swap w/h)


def test_all_states_render():
    from rizelikebap import sprite
    from rizelikebap.states import STATES
    for name in ('mine', 'chop', 'slash', 'pillar', 'faint', 'sit', 'climb', 'bye'):
        assert name in sprite.FRAME_COUNTS
        for i in range(38 if name == 'bye' else sprite.FRAME_COUNTS[name]):  # the end of bye is empty on purpose
            img = sprite.get_frame(name, i, 1, (0, 0), 4, 1.0)
            assert any(img.pixelColor(x, y).alpha() > 0
                       for x in range(img.width()) for y in range(img.height()))
    w = _win()
    for name in STATES:
        w.sm.force(name)
        w.tick(1 / 60)
        img = w.grab().toImage()
        assert any(img.pixelColor(x, y).alpha() > 0
                   for x in range(0, img.width(), 2) for y in range(0, img.height(), 2)), name


class _FakeApp:
    def __init__(self):
        self.quits = 0

    def quit(self):
        self.quits += 1


def _qwin():
    w = _win()
    w._app = _FakeApp()
    w.sm.force('idle')
    w.tick(1 / 60)
    return w


def test_quit_with_bye_plays_then_quits():
    w = _qwin()
    w.quit_with_bye()
    assert w.sm.state.name == 'bye'
    from rizelikebap.anim import BYE_FRAMES, FRAME_S
    for _ in range(int(BYE_FRAMES * FRAME_S * 30) + 60):
        w.tick(1 / 30)
    assert w.sm.state.name == 'bye' and w._app.quits == 1  # bye done, quit once


def test_quit_with_bye_idempotent():
    w = _qwin()
    w.quit_with_bye()
    w.sm.force('idle')
    w.quit_with_bye()  # no-op: must not restart bye
    assert w.sm.state.name == 'idle'


def test_quit_airborne_lands_first():
    w = _qwin()
    w.ctx.body.y = w.ctx.bounds.top + 50
    w.quit_with_bye()
    assert w.sm.state.name == 'fall' and w._app.quits == 0
    from rizelikebap.anim import BYE_FRAMES, FRAME_S
    names = set()
    for _ in range(int(BYE_FRAMES * FRAME_S * 30) + 120):
        w.tick(1 / 30)
        names.add(w.sm.state.name)
    assert 'bye' in names and w._app.quits == 1


def test_quit_safety_timeout():
    w = _qwin()
    w.quit_with_bye()
    w.ctx.bye_done = False
    from rizelikebap.anim import BYE_FRAMES, FRAME_S
    for _ in range(int((BYE_FRAMES * FRAME_S + 4) * 30)):
        w.ctx.bye_done = False  # never signals done
        w.tick(1 / 30)
    assert w._app.quits == 1


def test_menu_quit_action_uses_bye():
    w = _qwin()
    act = next(a for a in w._menu.actions() if a.text() == "Çıkış")
    act.trigger()
    assert w.sm.state.name == 'bye' and w._quit_t is not None


def _drive(monkeypatch):
    st = {}
    w = _win()
    for _ in range(300):
        w.tick(1 / 30)
        if w._grounded():
            break
    return w, st


def test_animation_menu_forces_all(monkeypatch):
    w, _ = _drive(monkeypatch)
    sub = next(a.menu() for a in w._menu.actions() if a.text() == "Animasyonlar")
    acts = list(sub.actions())
    assert len(acts) == 10  # every state except dragged, fall, slide, climb, bye, mlg
    for a in acts:
        a.trigger()
        assert w.sm.state.name in (a.data(), 'fall'), a.text()
        w.tick(1 / 60)
