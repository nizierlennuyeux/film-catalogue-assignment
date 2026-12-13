from modules.main_functions import (
    add_movie_name,
    add_release_date,
    add_genre,
    add_director,
    save_movie,
    id_max,
    id_min,
    ask_movie_id,
)
from classes import Movie, Catalogue, Math

"""
Внутри этого файла представлены функции, отвечающие за работу с меню.
"""


# Добавление фильма в БД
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
    print(f"\n{'🍿 ' * 12}\n\nФильм «{movie.name}» добавлен в базу.\n\n{'🍿 ' * 12}")


# Показ каталога фильмов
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


# Проставка оценок к каждому фильму с выбором через PRIMARY KEY
def option_three(conn):
    print("")
    option_two(conn)
    max_id = id_max(conn)
    if max_id is None:
        return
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


# Проставка отзывов к каждому фильму с выбором через PRIMARY KEY
def option_four(conn):
    print("")
    option_two(conn)
    max_id = id_max(conn)
    if max_id is None:
        return
    min_id = id_min(conn)
    if min_id is None:
        return
    movie_id = ask_movie_id(max_id, min_id)
    if movie_id is None:
        return
    note = input("Введите заметку о фильме: ")
    with conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE movies SET note = %s WHERE id = %s RETURNING name",
                (note, movie_id),
            )
            row = cursor.fetchone()
    if row is None:
        print(f"Фильму с id [{movie_id}] не была оставлена заметка, фильм не найдён.")
    else:
        print(f"Фильму «{row[0]}» оставлена заметка: «{note}».")
    return

# Проставка статуса просмотра к каждому фильму с выбором через PRIMARY KEY
def option_five(conn):
    while True:
        print("")
        option_two(conn)
        max_id = id_max(conn)
        if max_id is None:
            return
        min_id = id_min(conn)
        if min_id is None:
            return
        movie_id = ask_movie_id(max_id, min_id)
        if movie_id is None:
            return
        ans = input("Фильм просмотрен? 1 — да, 0 — нет: ").strip()
        if ans not in ("0", "1"):
            print("Введи 1 или 0.")
            continue
        is_watched = ans == "1"
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "UPDATE movies SET is_watched = %s WHERE id = %s RETURNING name",
                    (is_watched, movie_id),
                )
                row = cursor.fetchone()
        if row is None:
            print(f"Фильм с ID {movie_id} не найден.")
        else:
            status = "просмотрен" if is_watched else "не просмотрен"
            print(f"Статус фильма «{row[0]}» обновлён: {status}.")
        return

# Поиск фильма по фильтру
def option_six(conn):
    while True:
        name = input("Название или его часть (Enter — пропустить): ").strip()
        genre = input("Жанр (Enter — пропустить): ").strip()
        year_text = input("Год (Enter — пропустить): ").strip()
        rating_text = input("Оценка от 0 до 10 (Enter — пропустить): ").strip()
        status = input("Просмотрен? 1 — да, 0 — нет (Enter — пропустить): ").strip()
        try:
            year = int(year_text) if year_text else None
            rating = int(rating_text) if rating_text else None
        except ValueError:
            print("Год и оценка должны быть целыми числами.")
            return
        if rating is not None and not 0 <= rating <= 10:
            print("Оценка должна быть от 0 до 10.")
            return
        if status not in ("", "0", "1"):
            print("Для статуса введи 1, 0 или нажми Enter.")
            return
        is_watched = {"": None, "0": False, "1": True}[status]
        catalogue = Catalogue()
        with conn:
            with conn.cursor() as cursor:
                cursor.execute("""
                    SELECT name, release_date, genre, director, rating, note, is_watched
                    FROM movies
                    ORDER BY id
                """)
                rows = cursor.fetchall()
        for title, release_year, genres, director, movie_rating, note, watched in rows:
            movie = Movie(
                title,
                release_year,
                ", ".join(genres),
                director,
                rating=movie_rating,
                note=note or "",
                is_watched=watched,
            )
            catalogue.add(movie)
        catalogue.searcher(
            name=name or None,
            genre=genre or None,
            year=year,
            rating=rating,
            is_watched=is_watched,
        )
        return

# Считает статистику по БД с помощью методов класса Math
def option_seven(conn):
    with conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT name, release_date, genre, director, rating
                FROM movies
            """)
            rows = cursor.fetchall()
    movies = []
    for name, year, genres, director, rating in rows:
        movies.append(Movie(name, year, ", ".join(genres), director, rating=rating))
    stats = Math(movies)
    movie_count = stats.count_movies()
    if movie_count == 0:
        print("Каталог пока пуст.")
        return
    print(f"Всего фильмов: {movie_count}")
    average = stats.average_rating()
    if average is None:
        print("Средняя оценка: пока нет оценок.")
    else:
        print(f"Средняя оценка: {average:.2f} из 10")
    print("\nРаспределение по жанрам:")
    for genre, count in sorted(stats.genre_counts().items()):
        print(f"  {genre}: {count}")