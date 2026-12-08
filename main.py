"""
Добавлять фильм: название, год выпуска, жанр и режиссёр. - DONE
Отмечать фильм как просмотренный или запланированный к просмотру. - DONE
Ставить личную оценку по заданной шкале и добавлять короткую заметку. - DONE
Искать фильмы по названию, жанру или году. - DONE
Формировать подборки по жанру, оценке или статусу просмотра. - DONE
Считать статистику коллекции: количество фильмов, средняя оценка и распределение по жанрам.
"""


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
        if self._rating == None:
            print("Вы не ставили оценку этому фильму.")
        else:
            print(f"Оценка фильма: {self._rating}.")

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
        if len(self._note.strip()) > 0:
            print(f"Заметка о фильме: {self._note}")
        else:
            print("О фильме не сказано ни слова.")

    @note.setter
    def note(self, note):
        self._note = note

    @property
    def is_watched(self):
        return f"Статус просмотра фильма: {self._is_watched}"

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


ichi = Movie("Ichi the Killer", 2004, "gore, horror", "Takashi Miike")
alien = Movie("Alien 3", 1992, "horror, thriller", "David Fincher")
audition = Movie("Audition", 1999, "horror, gore", "Takashi Miike")

cat = Catalogue()

cat.add(ichi)
cat.add(alien)
cat.add(audition)

alien.rate = 5
audition.rate = 4
ichi.rate = 5

cat.searcher(rating=5, genre="horror")
