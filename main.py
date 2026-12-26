from __future__ import annotations

import getpass
import sys
import traceback


def _make_shortcut_cli() -> int:
    from securetube.shortcuts import create_shortcuts
    ok, _msg = create_shortcuts()
    return 0 if ok else 1


def main(argv: list) -> int:
    if "--make-shortcut" in argv:
        return _make_shortcut_cli()

    import os
    from PySide6.QtCore import QCoreApplication, Qt
    from PySide6.QtGui import QGuiApplication
    from PySide6.QtNetwork import QLocalServer, QLocalSocket
    from PySide6.QtWidgets import QApplication

    from securetube import APP_ID, APP_NAME, winutil
    from securetube.core import Core, KeyUnavailable, reset_keys
    from securetube.dialogs import DarkMessageBox, LoginDialog, confirm, notify
    from securetube.i18n import set_language, tr
    from securetube.icons import app_icon
    from securetube import theme
    from securetube.theme import build_qss, font, pick_family
    from securetube.vault import VaultError

    QGuiApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    os.environ.setdefault("QTWEBENGINE_CHROMIUM_FLAGS",
                          "--force-webrtc-ip-handling-policy=disable_non_proxied_udp --disable-background-networking")
    QCoreApplication.setAttribute(Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
    try:
        from PySide6 import QtWebEngineWidgets
    except Exception:
        pass
    winutil.set_app_id(APP_ID)
    app = QApplication(argv)
    app.setApplicationName(APP_NAME)
    app.setQuitOnLastWindowClosed(False)
    app.setStyle("Fusion")
    pick_family()
    app.setFont(font(14))
    app.setStyleSheet(build_qss())
    app.setWindowIcon(app_icon())

    def on_error(exc_type, exc, tb):
        if sys.stderr:
            traceback.print_exception(exc_type, exc, tb)
        try:
            box = DarkMessageBox()
            box.setWindowTitle(APP_NAME)
            box.setText("<b>" + tr("Что-то пошло не так") + "</b>")
            box.setInformativeText(f"{exc_type.__name__}: {exc}" + tr(
                "\n\nДанные не потеряны. Если ошибка повторяется, перезапустите программу."))
            box.exec()
        except Exception:
            pass
    sys.excepthook = on_error

    name = f"securetube-{getpass.getuser()}"
    sock = QLocalSocket()
    sock.connectToServer(name)
    if sock.waitForConnected(300):
        sock.write(b"show")
        sock.flush()
        sock.waitForBytesWritten(300)
        return 0
    QLocalServer.removeServer(name)
    server = QLocalServer()
    server.setSocketOptions(QLocalServer.SocketOption.UserAccessOption)
    if not server.listen(name):
        sock = QLocalSocket()
        sock.connectToServer(name)
        if sock.waitForConnected(300):
            sock.write(b"show")
            sock.flush()
            sock.waitForBytesWritten(300)
        return 0

    try:
        core = Core()
    except KeyUnavailable as e:
        if not confirm(None, tr("Не удаётся открыть данные"),
                       tr("{err}.\n\nМожно начать заново: библиотека и настройки будут созданы с нуля, "
                          "пароль вернётся к стартовому. Видео в папке хранения останутся на диске.", err=e),
                       ok=tr("Начать заново"), cancel=tr("Выйти")):
            return 1
        reset_keys()
        core = Core()
    except VaultError as e:
        notify(None, tr("Не хватает компонента"), str(e))
        return 1
    except OSError as e:
        notify(None, tr("Нет доступа к данным"),
               tr("Не удалось подготовить папку данных: {err}", err=e.strerror or e))
        return 1
    statuses = core.load()
    set_language(str(core.settings.get("lang")))
    core.ext.scan()
    theme.apply(core.ext.theme(str(core.settings.get("theme"))), core.ext.accent(str(core.settings.get("accent"))))

    try:
        if LoginDialog(core.auth).exec() != LoginDialog.DialogCode.Accepted:
            return 0
    except OSError as e:
        notify(None, tr("Нет доступа к данным"),
               tr("Не удалось прочитать состояние входа: {err}", err=e.strerror or e))
        return 1

    from securetube.main_window import MainWindow
    win = MainWindow(core)
    server.newConnection.connect(lambda: (server.nextPendingConnection(), win.bring_to_front()))
    win.show()
    win.report_status(statuses)
    win.startup_tasks()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
