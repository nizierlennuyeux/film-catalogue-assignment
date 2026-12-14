from modules.database import connect_to_db
from modules.menu_ui import menu
import psycopg2

"""
Основной исполнительный файл проекта
"""


def main():
    # Подключаемся к БД, запускаем меню и закрываем соединение при выходе
    try:
        conn = connect_to_db()
    except psycopg2.OperationalError as error:
        print(f"Не удалось подключиться к PostgreSQL.\n{error}")
        return
    except UnicodeDecodeError:
        print("Ошибка подключения. Проверьте пароль, порт и название базы данных.")
        return
    try:
        menu(conn)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
