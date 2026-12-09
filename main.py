from database import connect_to_db
from ui import menu

"""
Основной исполнительный файл проекта
"""

def main():
    conn = connect_to_db()
    try:
        menu(conn)
    finally:
        conn.close()


main()
