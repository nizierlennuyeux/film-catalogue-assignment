import os
import argparse
from getpass import getpass
import psycopg2


class Movie:
    def __init__(
        self,
        name,
        release_date,
        genre,
        director,
        rating=None,
        note="",
        is_watched=False,
    ):
        self.name = name
        self.release_date = release_date
        self.genre = [x for x in genre.lower().split(", ")]
        self.director = director
        self._rating = rating
        self._note = note
        self._is_watched = is_watched

    @property
    def rate(self):
        return self._rating

    @rate.setter
    def rate(self, score):
        try:
            score = int(score)
            if 0 <= score <= 10:
                if self._rating == None:
                    self._rating = score
                    print(f"Фильму поставлена оценка {score}.")
                elif isinstance(self._rating, int) == True:
                    self._rating = score
            else:
                print("В каталоге используется десятибальная шкала оценивая фильмов.")
        except ValueError:
            print("Оценка должна быть целочисленным числом.")

    @property
    def note(self):
        return self._note

    @note.setter
    def note(self, note):
        self._note = note

    @property
    def is_watched(self):
        return self._is_watched

    @is_watched.setter
    def is_watched(self, flag):
        if flag == False:
            self._is_watched = False
        elif flag == True:
            self._is_watched = True
        else:
            return f"Аргумент должен быть булевым значением ('True', 'False')"


class Catalogue:
    def __init__(self):
        self.movies = []
        self.genres = []
        self.date = []

    def add(self, movie):
        self.movies.append(movie)

    def searcher(self, name=None, genre=None, year=None, rating=None, is_watched=None):
        if year is not None:
            year = int(year)
        parameters = {
            "Название": name,
            "Жанр": genre,
            "Год": year,
            "Оценка": rating,
            "Статус просмотра": is_watched,
        }
        if any(value is not None for value in parameters.values()):
            print("Поиск по параметрам:")
            for key, value in parameters.items():
                if value is not None:
                    print(f"{key}: {value}")
        for movie in self.movies:
            name_matches = name is None or name.lower() in movie.name.lower()
            genre_matches = genre is None or genre.lower() in movie.genre
            year_matches = year is None or year == movie.release_date
            rating_matches = rating is None or rating == movie._rating
            is_watched_matches = is_watched is None or is_watched == movie._is_watched
            if (
                name_matches
                and genre_matches
                and year_matches
                and rating_matches
                and is_watched_matches
            ):
                print(
                    f"Название фильма: {movie.name}; "
                    f"жанр(ы): {", ".join(movie.genre)}; год: {movie.release_date}; "
                    f"оценка: {movie._rating}; статус просмотра: {movie._is_watched}"
                )


class Math: ...


def menu(conn):
    while True:
        inp = input(
            "===============================================\n\n"
            "Здравствуй! Ты открыл свой личный каталог фильмов.\n\n"
            "Ты можешь использовать следующие команды:\n"
            "1. Добавить фильм в базу данных (название, год выпуска, жанр(ы), режиссер)\n"
            "2. Показать каталог\n"
            "3. Поставить оценку фильму\n"
            "4. Написать отзыв к фильму\n"
            "5. Отметить, является ли фильм просмотренным\n"
            "6. Поиск конкретного фильма / создание подборки по определенным параметрам\n"
            "7. Статистика коллекции\n"
            "8. Сохранить коллекцию в формате .csv\n"
            "9. Удалить фильм\n"
            "0. Выйти\n\n"
            "Введи, пожалуйста, номер команды.\n\n"
            "===============================================\n\n"
            "Номер команды: "
        )
        print(" ")
        if inp not in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            print("Номер команды должен быть целочисленным числом от 0 до 9.")
            continue

        if inp.strip() == "0":
            break

        if inp.strip() == "1":
            option_one(conn)

        if inp.strip() == "2":
            option_two(conn)

        if inp.strip() == "3":
            option_three(conn)


def option_one(conn):
    name = add_movie_name()
    if not name:
        return
    release_date = add_release_date()
    if not release_date:
        return
    genre = add_genre()
    if not genre:
        return
    director = add_director()
    if not director:
        return
    movie = Movie(name, release_date, genre, director)
    save_movie(conn, movie)
    print(f"Фильм «{movie.name}» добавлен в базу.")


def option_two(conn):
    with conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT id, name, release_date, genre, director, rating, note, is_watched
                FROM movies
                ORDER BY id
            """)
            rows = cursor.fetchall()

    if not rows:
        print("Каталог пока пуст.")
        return

    for movie_id, name, year, genres, director, rating, note, is_watched in rows:
        print(
            f"[{movie_id}] {name} ({year}) | {", ".join(genres)} | {director} | {rating} | {note} | {is_watched}\n"
        )


def option_three(conn):
    option_two(conn)
    while True:
        try:
            movie_id = int(
                input("Введи id фильма, которому ты хочешь поставить оценку: ")
            )
            score = int(input("Введи оценку (от 0 до 10): "))
        except ValueError:
            while True:
                ans = input(
                    "\nID и оценка должны быть целыми числами. Исправим?\n"
                    "1. Да\n"
                    "2. Нет\n\n"
                    "Введи ответ: "
                )
                if ans == "1":
                    break
                elif ans == "2":
                    return
                else:
                    continue
            continue
        if not 0 <= score <= 10:
            print("Оценка должна быть от 0 до 10.")
            continue
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "UPDATE movies SET rating = %s WHERE id = %s RETURNING name",
                    (score, movie_id),
                )
                row = cursor.fetchone()
        if row is None:
            print(f"Фильм с ID {movie_id} не найден.")
        else:
            print(f"Фильму «{row[0]}» поставлена оценка {score}.")
        return


def add_movie_name():
    while True:
        name = input(
            "===============================================\n\n"
            "Если ты хочешь добавить фильм, то ты должен располагать некоторой информацией о нём для добавления в базу данных. Начнём с названия.\n\n"
            "===============================================\n\n"
            "Введи название фильма: "
        ).strip()
        if name:
            return name
        while True:
            ans = input(
                "\nНазвание фильма должно быть в текстовом формате. Попробовать ещё раз?\n"
                "1. Да\n"
                "2. Нет\n\n"
                "Введи ответ: "
            ).strip()
            if ans == "1":
                break
            elif ans == "2":
                return None
            else:
                print("Ответ должен состоять из цифры от 1 до 2.")
                continue


def add_release_date():
    while True:
        release_date = input(
            "===============================================\n\n"
            "Отлично, название зафиксировано. Продолжим теперь годом релиза.\n\n"
            "Введи год релиза фильма: "
        ).strip()
        try:
            return int(release_date)
        except ValueError:
            while True:
                ans = input(
                    "\nГод релиза фильма должен быть в цифровом формате (Пример: 1900). Попробовать ещё раз?\n"
                    "1. Да\n"
                    "2. Нет\n\n"
                    "Введи ответ: "
                ).strip()
                if ans == "1":
                    break
                elif ans == "2":
                    return None
                else:
                    print("Ответ должен состоять из цифры от 1 до 2.")
                    continue


def add_genre():
    while True:
        genre = input(
            "\n\n===============================================\n\n"
            "Отлично, год релиза зафиксирован. Продолжим теперь с жанрами фильма.\n\n"
            "Введи жанр(ы) фильма через запятую: "
        ).strip()
        genres = [part.strip() for part in genre.split(",")]
        if all(genres):
            return ", ".join(genres)
        while True:
            ans = input(
                "\n\nВведи хотя бы один жанр. Между запятыми должен быть жанр. Попробуем снова?\n"
                "1. Да\n"
                "2. Нет\n\n"
                "Введи ответ: "
            ).strip()
            if ans == "1":
                break
            elif ans == "2":
                return None
            else:
                print("Ответ должен состоять из цифры от 1 до 2.")
                continue


def add_director():
    while True:
        director = input(
            "\n\n===============================================\n\n"
            "Отлично, жанр(ы) зафиксирован(ы). Осталось ввести только имя режиссера.\n\n"
            "Введи имя режиссера фильма: "
        ).strip()
        if director:
            return director
        else:
            while True:
                ans = input(
                    "\nИмя режиссера должно быть в текстовом формате. Попробовать ещё раз?\n"
                    "1. Да\n"
                    "2. Нет\n\n"
                    "Введи ответ: "
                ).strip()
                if ans == "1":
                    break
                elif ans == "2":
                    return None
                else:
                    print("Ответ должен состоять из цифры от 1 до 2.")
                    continue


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


def main():
    conn = connect_to_db()
    try:
        menu(conn)
    finally:
        conn.close()


main()
