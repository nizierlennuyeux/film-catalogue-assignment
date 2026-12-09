"""
Файл основных функций.

add_movie_name, add_release_date(), add_genre(), add_director() нужны для реализации первой опции в меню. Эти функции возвращают переменные, которые в будуем 
подстраиваются под атрибуты объекта класса Movie.

Функция save_movie(conn, movie) добавляет в БД фильмы через команды SQL и библиотеку psycopg2. 
"""

def add_movie_name():
    while True:
        name = input(
            f"{'=' * 40}\n\nЕсли ты хочешь добавить фильм, то ты должен располагать некоторой информацией о нём для добавления в базу данных. Начнём с названия.\n\n"
            "Введи название фильма: "
        ).strip()
        if name:
            return name
        while True:
            ans = input(
                f"{'=' * 40}\nНазвание фильма должно быть в текстовом формате. Попробовать ещё раз?\n{'=' * 40}\n\n"
                "1. Да\n"
                "2. Нет\n\n"
                "Введи ответ: "
            ).strip()
            if ans == "1":
                break
            elif ans == "2":
                return None
            else:
                print(f"{'=' * 40}\nОтвет должен состоять из цифры от 1 до 2.\n{'=' * 40}")
                continue


def add_release_date():
    while True:
        release_date = input(
            f"\n{'=' * 40}\n\nОтлично, название зафиксировано. Продолжим теперь годом релиза.\n\n"
            "Введи год релиза фильма: "
        ).strip()
        try:
            return int(release_date)
        except ValueError:
            while True:
                ans = input(
                    f"{'=' * 40}\nГод релиза фильма должен быть в цифровом формате (Пример: 1900). Попробовать ещё раз?\n{'=' * 40}\n\n"
                    "1. Да\n"
                    "2. Нет\n\n"
                    "Введи ответ: "
                ).strip()
                if ans == "1":
                    break
                elif ans == "2":
                    return None
                else:
                    print(f"{'=' * 40}\nОтвет должен состоять из цифры от 1 до 2.{'=' * 40}\n")
                    continue


def add_genre():
    while True:
        genre = input(
            f"\n{'=' * 40}\n\nОтлично, год релиза зафиксирован. Продолжим теперь с жанрами фильма.\n\n{'=' * 40}\n\n"
            "Введи жанр(ы) фильма через запятую: "
        ).strip()
        genres = [part.strip() for part in genre.split(",")]
        if all(genres):
            return ", ".join(genres)
        while True:
            ans = input(
                f"{'=' * 40}\nВведи хотя бы один жанр. Между запятыми должен быть жанр. Попробуем снова?\n{'=' * 40}\n\n"
                "1. Да\n"
                "2. Нет\n\n"
                "Введи ответ: "
            ).strip()
            if ans == "1":
                break
            elif ans == "2":
                return None
            else:
                print(f"{'=' * 40}\nОтвет должен состоять из цифры от 1 до 2.\n{'=' * 40}")
                continue


def add_director():
    while True:
        director = input(
            f"\n{'=' * 40}\n\nОтлично, жанр(ы) зафиксирован(ы). Осталось ввести только имя режиссера.\n\n"
            "Введи имя режиссера фильма: "
        ).strip()
        if director:
            return director
        else:
            while True:
                ans = input(
                    f"{'=' * 40}\nИмя режиссера должно быть в текстовом формате. Попробовать ещё раз?\n{'=' * 40}\n\n"
                    "1. Да\n"
                    "2. Нет\n\n"
                    "Введи ответ: "
                ).strip()
                if ans == "1":
                    break
                elif ans == "2":
                    return None
                else:
                    print(f"{'=' * 40}\nОтвет должен состоять из цифры от 1 до 2.\n{'=' * 40}")
                    continue

def save_movie(conn, movie):
    with conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO movies (name, release_date, genre, director)
                VALUES (%s, %s, %s, %s)
                """,
                (movie.name, movie.release_date, movie.genre, movie.director),
            )