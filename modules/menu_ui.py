from modules.menu_options import (
    option_one,
    option_two,
    option_three,
    option_four,
    option_five,
    option_six,
    option_seven,
    option_eight,
    option_nine,
)

"""
Файл с интерфейсом программы.
"""


def menu(conn):
    while True:
        print(
            "\n=== Каталог фильмов ===\n"
            "1. Добавить фильм\n2. Показать каталог\n"
            "3. Поставить оценку\n4. Оставить заметку\n"
            "5. Изменить статус просмотра\n"
            "6. Найти фильм по фильтрам\n"
            "7. Показать статистику\n8. Импорт и экспорт\n"
            "9. Удалить фильм\n0. Выйти\n"
        )
        inp = input("Выбери команду: ").strip()
        if inp not in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            print(
                f"{'=' * 40}\nНомер команды должен быть целочисленным числом от 0 до 9.\n{'=' * 40}"
            )
            continue

        if inp.strip() == "0":
            break

        if inp.strip() == "1":
            option_one(conn)

        if inp.strip() == "2":
            option_two(conn)

        if inp.strip() == "3":
            option_three(conn)

        if inp.strip() == "4":
            option_four(conn)

        if inp.strip() == "5":
            option_five(conn)

        if inp.strip() == "6":
            option_six(conn)

        if inp.strip() == "7":
            option_seven(conn)

        if inp.strip() == "8":
            option_eight(conn)

        if inp.strip() == "9":
            option_nine(conn)
