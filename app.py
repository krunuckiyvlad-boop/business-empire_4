"""Запуск сервера BUSINESS EMPIRE.

Локально:   python app.py
На Render:  gunicorn -w 1 --threads 100 app:app
"""
import os

from flask import Flask

from config import Config
from database.db import init_db
from server import socketio


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    from server.routes import bp
    app.register_blueprint(bp)

    # Імпорт реєструє мережеві обробники на об'єкті socketio.
    from server import events  # noqa: F401

    socketio.init_app(
        app,
        async_mode="threading",
        cors_allowed_origins=app.config["CORS_ORIGINS"],
    )
    init_db(app)
    return app


app = create_app()


if __name__ == "__main__":
    socketio.run(
        app,
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=app.config["DEBUG"],
        allow_unsafe_werkzeug=True,
    )
