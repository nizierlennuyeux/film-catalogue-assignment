from psycopg2 import Error

from modules.database import connect_to_db


def check_connection():
    try:
        conn = connect_to_db()
    except Error as error:
        print(f"Не удалось подключиться к PostgreSQL.\n{error}")
        return

    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, name FROM movies ORDER BY id LIMIT 1")
            row = cursor.fetchone()

        if row is None:
            print("Подключение работает. Таблица movies пока пуста.")
        else:
            movie_id, name = row
            print(f"Подключение работает. Первый фильм — [{movie_id}] {name}.")
    except Error as error:
        print(f"Подключение установлено, но запрос не выполнился.\n{error}")
    finally:
        conn.close()


if __name__ == "__main__":
    check_connection()
