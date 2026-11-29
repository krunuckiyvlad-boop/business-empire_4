import os
import sys
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

# База тестів — у тимчасовій папці, щоб не створювати файл у проєкті.
_tmp = tempfile.mkdtemp()
os.environ.setdefault("DATABASE_PATH", os.path.join(_tmp, "import.db"))


@pytest.fixture
def app(tmp_path):
    from app import create_app
    from config import TestConfig

    class Cfg(TestConfig):
        DATABASE_PATH = str(tmp_path / "test.db")

    return create_app(Cfg)


@pytest.fixture
def client(app):
    return app.test_client()
