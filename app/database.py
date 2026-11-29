import os
from contextlib import contextmanager

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()


@contextmanager
def conexion():
    url = os.getenv("DATABASE_URL")
    if not url:
        raise psycopg.OperationalError("DATABASE_URL sin configurar")
    with psycopg.connect(url, row_factory=dict_row, connect_timeout=5) as db:
        db.execute("SET TIME ZONE 'Europe/Madrid'")
        yield db
