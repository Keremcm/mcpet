import os
import signal
import sys


def main() -> int:
    from rizelikebap import platform

    platform.prepare_env()  # must run before Qt is imported

    from PyQt6.QtCore import QTimer
    from PyQt6.QtWidgets import QApplication

    from rizelikebap.window import RizeliKebapWindow

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # tray keeps the app alive
    from PyQt6.QtCore import QLockFile, QStandardPaths
    tmp = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.TempLocation)
    lock = QLockFile(os.path.join(tmp, f"rizelikebap-{os.getuid() if hasattr(os, 'getuid') else os.environ.get('USERNAME', 'user')}.lock"))  # one pet per user; stale locks are detected by PID
    if not lock.tryLock(0):
        print("rizelikebap is already running", file=sys.stderr)
        return 0
    win = RizeliKebapWindow(app)
    win.show()
    quit_ms = os.environ.get("RIZELIKEBAP_QUIT_MS")  # for headless smoke runs
    if quit_ms:
        QTimer.singleShot(int(quit_ms), app.quit)
    # service stop must be instant: no goodbye animation on signals
    for name in ("SIGTERM", "SIGINT", "SIGHUP"):
        sig = getattr(signal, name, None)
        if sig is not None:
            signal.signal(sig, lambda *_: app.quit())
    tick = QTimer()  # wakes the interpreter so Python signal handlers run
    tick.start(200)
    tick.timeout.connect(lambda: None)
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
