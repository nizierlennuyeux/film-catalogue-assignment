import os
import psycopg2
from getpass import getpass

def connect_to_db():
    password = os.getenv("PGPASSWORD")
    if password is None:
        password = getpass("Пароль PostgreSQL: ")

    return psycopg2.connect(
        host="localhost",
        dbname="film_catalogue",
        user="postgres",
        password=password,
    )