'''
Добавлять фильм: название, год выпуска, жанр и режиссёр. - DONE
Отмечать фильм как просмотренный или запланированный к просмотру. - DONE
Ставить личную оценку по заданной шкале и добавлять короткую заметку. - DONE
Искать фильмы по названию, жанру или году.
Формировать подборки по жанру, оценке или статусу просмотра.
Считать статистику коллекции: количество фильмов, средняя оценка и распределение по жанрам.
'''

class Movie:
    def __init__(self, name, release_date, genre, director, rating = None, note = ""):
        self.name = name
        self.release_date = release_date
        self.genre = genre
        self.director = director
        self._rating = rating
        self._note = note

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


class Catalogue:
    def __init__(self, movie, rating = None, is_planned = False):
        self.movie = movie
        self.rating = rating
        self._is_planned = is_planned
        self.movies = []
        self.genres = []

    @property
    def list_of_movies(self):
        return self.movies

    def add(self, movie):
        self.movies.append(movie[self.name])

    @property
    def is_planned(self):
        if self._is_planned == True:
            return "Фильм запланирован к просмотру"
        if self._is_planned == False:
            return "Фильм не запланирован к просмотру"

    @is_planned.setter
    def is_planned(self, boolean):
        if boolean == True or boolean == False:
            is_planned = boolean
            return f"Текущий статус просмотренности фильма: {boolean}"
        else:
            return "Статус фильма назначается булевым значением"

ichi = Movie("Ichi the Killer", 2004, "gore", "Takashi Miike")
ichi.rate
ichi.rate = 5
ichi.rate
ichi.note = "Очень крутой фильм, мне понравился"
ichi.note
    


