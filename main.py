import os
import argparse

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
        self.genre = [
            x for x in genre.lower().split(", ")
        ]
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

class Math:
    ...

def menu():
    while True:
        inp = input("===============================================\n\n"
        "Здравствуй! Ты открыл свой личный каталог фильмов.\n\n" \
        "Ты можешь использовать следующие команды:\n" \
        "1. Добавить фильм в базу данных (название, год выпуска, жанр(ы), режиссер)\n" \
        "2. Создать каталог\n" \
        "3. Добавить фильм в каталог\n" \
        "4. Поставить оценку фильму\n" \
        "5. Написать отзыв к фильму\n" \
        "6. Отметить, является ли фильм просмотренным\n" \
        "7. Поиск конкретного фильма / создание подборки по определенным параметрам\n" \
        "8. Статистика коллекции\n" \
        "9. Сохранить коллекцию в формате .xlsx\n" \
        "0. Выйти\n\n" \
        "Введи, пожалуйста, номер команды.\n\n" \
        "===============================================\n\n" \
        "Номер команды: ")

        if inp not in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            raise ValueError("Номер команды должен быть целочисленным числом от 0 до 9.")

        if inp.strip() == "0":
            break

        if inp.strip() == "1":
            option_one()

def option_one():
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

def add_movie_name():
    while True:
        name = input("===============================================\n\n" \
        "Если ты хочешь добавить фильм, то ты должен располагать некоторой информацией о нём для добавления в базу данных. Начнём с названия.\n\n" \
        "===============================================\n\n" \
        "Введи название фильма: ").strip()
        if name:
            return name
        while True:
            ans = input("\nНазвание фильма должно быть в текстовом формате. Попробовать ещё раз?\n" \
            "1. Да\n" \
            "2. Нет\n\n" \
            "Введи ответ: ").strip()
            if ans == "1":
                break
            elif ans == "2":
                return None
            else:
                print("Ответ должен состоять из цифры от 1 до 2.")
                continue

def add_release_date():
    while True:
        release_date = input("===============================================\n\n" \
        "Отлично, название зафиксировано. Продолжим теперь годом релиза.\n\n" \
        "Введи год релиза фильма: ").strip()
        try:
            return int(release_date)
        except ValueError:
            while True:
                ans = input("\nГод релиза фильма должен быть в цифровом формате (Пример: 1900). Попробовать ещё раз?\n" \
                    "1. Да\n" \
                    "2. Нет\n\n" \
                    "Введи ответ: ").strip()
                if ans == "1":
                    break
                elif ans == "2":
                    return None
                else:
                    print("Ответ должен состоять из цифры от 1 до 2.")
                    continue

def add_genre():
    while True:
        genre = input("\n\n===============================================\n\n" \
        "Отлично, год релиза зафиксирован. Продолжим теперь с жанрами фильма.\n\n" \
        "Введи жанр(ы) фильма через запятую: ").strip()
        genres = [part.strip() for part in genre.split(",")]
        if all(genres):
            return ", ".join(genres)
        while True:
            ans = input("\n\nВведи хотя бы один жанр. Между запятыми должен быть жанр. Попробуем снова?\n" \
            "1. Да\n" \
            "2. Нет\n\n" \
            "Введи ответ: ").strip()
            if ans == "1":
                break
            elif ans == "2":
                return None
            else:
                print("Ответ должен состоять из цифры от 1 до 2.")
                continue

def add_director():
    while True:
        director = input("\n\n===============================================\n\n" \
        "Отлично, жанр(ы) зафиксирован(ы). Осталось ввести только имя режиссера.\n\n" \
        "Введи имя режиссера фильма: ").strip()
        if director:
            return director
        else:
            while True:
                ans = input("\nИмя режиссера должно быть в текстовом формате. Попробовать ещё раз?\n" \
                "1. Да\n" \
                "2. Нет\n\n" \
                "Введи ответ: ").strip()
                if ans == "1":
                    break
                elif ans == "2":
                    return None
                else:
                    print("Ответ должен состоять из цифры от 1 до 2.")
                    continue
            
def main():
    menu()



main()