import os
import psycopg2
from getpass import getpass


def connect_to_db():
    # Получаем пароль из переменной окружения
    password = os.getenv("PGPASSWORD")

    # Если переменной нет, запрашиваем пароль вручную
    if not password:
        password = getpass("Пароль PostgreSQL: ")

    # Подключаемся к базе данных
    return psycopg2.connect(
        host="localhost",
        dbname="film_catalogue",
        user="postgres",
        password=password,
    )
