"""Зв'язок із гравцями: сторінки сайту та мережеві дії.

Об'єкт socketio живе тут, щоб events.py і app.py брали той самий екземпляр.
"""
from flask_socketio import SocketIO

socketio = SocketIO()
