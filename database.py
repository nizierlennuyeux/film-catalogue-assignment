import psycopg2
from getpass import getpass


def connect_to_db():
    password = getpass("Пароль PostgreSQL: ")
    # Подключение к локальной БД
    return psycopg2.connect(
        host="localhost",
        dbname="film_catalogue",
        user="postgres",
        password=password,
    )