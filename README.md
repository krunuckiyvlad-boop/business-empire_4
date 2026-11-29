# BUSINESS EMPIRE

Онлайн-гра про бізнес для 2–4 гравців на телефоні. Сервер — Flask і Flask-SocketIO.

## Запуск на комп'ютері

Потрібен Python 3.12 або новіший.

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements-dev.txt
python app.py
```

Відкрий у браузері http://localhost:5000. Напис «Онлайн» внизу сторінки означає, що зв'язок із сервером працює.

## Перевірка тестами

```bash
pytest
```

## Публікація на Render

1. Завантаж проєкт на GitHub.
2. На Render: **New → Blueprint** і обери репозиторій. Render прочитає `render.yaml`.
3. Секретний ключ `SECRET_KEY` Render створить сам.

Що треба знати:
- Сервер працює одним процесом (`-w 1`), бо так вимагає Flask-SocketIO.
- Безкоштовний сервер засинає після 15 хвилин без відвідувачів, а прокидається приблизно хвилину.
- Файл бази SQLite на безкоштовному Render зникає після перезапуску. Постійну базу обираємо до етапу 9.
- Версію Python задає файл `.python-version`.

## Структура

- `game/` — правила гри, без мережі.
- `server/` — сторінки сайту й мережеві дії.
- `database/` — збереження партій.
- `templates/`, `static/` — те, що бачить гравець.
- `tests/` — автоматичні перевірки.
