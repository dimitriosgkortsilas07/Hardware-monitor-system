import sys
import threading
from pathlib import Path

from flask import Flask
from werkzeug.serving import make_server

from PySide6.QtWidgets import QApplication
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtCore import QUrl

BASE_DIR = Path(__file__).resolve().parent

from app import app

app.template_folder = str(BASE_DIR / "templates")


def start_server():
    server = make_server("127.0.0.1", 5000, app)
    server.serve_forever()


if __name__ == "__main__":
    thread = threading.Thread(
        target=start_server,
        daemon=True
    )
    thread.start()

    qt_app = QApplication(sys.argv)

    window = QWebEngineView()
    window.setWindowTitle("Infra Monitor")
    window.resize(1200, 800)
    window.load(QUrl("http://127.0.0.1:5000"))
    window.show()

    sys.exit(qt_app.exec())