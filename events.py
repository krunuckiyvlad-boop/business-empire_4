"""Мережеві дії гравців.

Правило архітектури: телефон лише надсилає прохання, а сервер перевіряє
гравця, чергу ходу, гроші й правила. Ігрові дії з'являться на наступних
етапах; поки що тут лише перевірка зв'язку.
"""
from flask_socketio import emit

from server import socketio


@socketio.on("connect")
def on_connect(auth=None):
    emit("server_hello", {"ok": True})


@socketio.on("ping_server")
def on_ping(data=None):
    """Телефон перевіряє зв'язок; відповідь приходить у callback."""
    return {"ok": True}
