"""
Файл основных функций.

add_movie_name, add_release_date(), add_genre(), add_director() нужны для реализации первой опции в меню. Эти функции возвращают переменные, которые в будуем
подстраиваются под атрибуты объекта класса Movie.

Функция save_movie(conn, movie) добавляет в БД фильмы через команды SQL и библиотеку psycopg2.
"""


# Сохраняет название фильма в переменную
def add_movie_name():
    while True:
        name = input("Введи название фильма: ").strip()
        if name:
            return name
        if not ask_retry("Название фильма не может быть пустым."):
            return None


# Сохраняет год релиза в переменную
def add_release_date():
    while True:
        release_date = input("Введи год релиза: ").strip()
        try:
            return int(release_date)
        except ValueError:
            if not ask_retry("Год релиза не может быть пустым"):
                return None


# Сохраняет жанры в переменную
def add_genre():
    while True:
        genre = input("Введи жанр(ы) фильма через запятую: ").strip()
        genres = [part.strip() for part in genre.split(",")]
        if all(genres):
            return ", ".join(genres)
        if not ask_retry("Введи хотя бы один жанр. Между запятыми должен быть жанр."):
            return None


# Сохраняет имя режиссера в переменную
def add_director():
    while True:
        director = input("Введи имя режиссёра: ").strip()
        if director:
            return director
        if not ask_retry("Имя режиссёра не может быть пустым."):
            return None


# Сохраняет фильм в БД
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


# Возвращает число фильмов в БД
def id_max(conn):
    with conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT MAX(id) FROM movies """)
            return cursor.fetchone()[0]


# Возвращает самый маленький доступный id в каталоге
def id_min(conn):
    with conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT MIN(id) FROM movies """)
            return cursor.fetchone()[0]


# Сокращает повторяющийся код с запросом id в функциях опций меню
def ask_movie_id(max_id, min_id):
    while True:
        answer = input(
            f"Введи ID фильма от {min_id} до {max_id} (Enter — отмена): "
        ).strip()
        if not answer:
            return None
        try:
            movie_id = int(answer)
        except ValueError:
            print("ID должен быть целым числом.")
            continue
        if min_id <= movie_id <= max_id:
            return movie_id
        print(f"Введи ID от {min_id} до {max_id}.")


# Сокращает код с запросом повтора в функциях опций меню
def ask_retry(message):
    while True:
        answer = input(
            f"\n{message}\n"
            "Попробовать ещё раз?\n"
            "1. Да\n"
            "2. Нет\n"
            "Введи ответ: "
        ).strip()
        if answer == "1":
            return True
        if answer == "2":
            return False
        print("Введи 1 или 2.")
