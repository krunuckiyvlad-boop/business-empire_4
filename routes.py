"""Сторінки сайту."""
from flask import Blueprint, abort, jsonify, render_template

from game.rooms import is_valid_room_code

bp = Blueprint("pages", __name__)


@bp.get("/")
def index():
    return render_template("index.html")


@bp.get("/lobby")
def lobby():
    return render_template("lobby.html")


@bp.get("/game/<code>")
def game(code):
    code = code.upper()
    if not is_valid_room_code(code):
        abort(404)
    return render_template("game.html", room_code=code)


@bp.get("/health")
def health():
    """Перевірка для Render: сервер живий."""
    return jsonify(status="ok")
