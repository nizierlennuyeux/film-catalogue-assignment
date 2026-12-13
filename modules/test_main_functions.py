from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from main_functions import (
    add_director,
    add_genre,
    add_movie_name,
    add_release_date,
    ask_movie_id,
    id_max,
    id_min,
    save_movie,
)


# Проверяем, что функция убирает пробелы по краям названия.
def test_movie_name():
    # Внутри with patch временно заменяет input().
    # return_value задаёт строку, которую вернёт каждый вызов input().
    with patch("builtins.input", return_value="  Alien 3  "):
        assert add_movie_name() == "Alien 3"


# Проверяем, что ввод названия можно отменить.
def test_cancel_movie_name():
    # side_effect выдаёт ответы по очереди, по одному на вызов input().
    # Сначала пользователь нажимает Enter, затем выбирает «Нет».
    with patch("builtins.input", side_effect=["", "2"]):
        assert add_movie_name() is None


# Проверяем, что функция преобразует строку с годом в целое число.
def test_release_date():
    with patch("builtins.input", return_value="1992"):
        assert add_release_date() == 1992


# Проверяем повторный ввод года после ошибки.
def test_retry_release_date():
    # «abc» вызывает ошибку преобразования, «1» означает «Да»,
    # а «1992» — исправленный ввод.
    with patch("builtins.input", side_effect=["abc", "1", "1992"]):
        assert add_release_date() == 1992


# Проверяем, что функция оформляет жанры через запятую и пробел.
def test_genre():
    with patch("builtins.input", return_value="horror,thriller"):
        assert add_genre() == "horror, thriller"


# Проверяем повторный ввод, если между запятыми пропущен жанр.
def test_retry_genre():
    # Пользователь вводит ошибочный список, соглашается повторить
    # ввод и затем указывает один корректный жанр.
    with patch("builtins.input", side_effect=["horror,,thriller", "1", "horror"]):
        assert add_genre() == "horror"


# Проверяем повторный ввод, если между запятыми пропущен жанр.
def test_retry_genre():
    # Пользователь вводит ошибочный список, соглашается повторить
    # ввод и затем указывает один корректный жанр.
    with patch("builtins.input", side_effect=["horror,,thriller", "1", "horror"]):
        assert add_genre() == "horror"


# Проверяем, что функция принимает только целый ID в заданном диапазоне.
def test_movie_id():
    # «abc» — не число, 3 ниже минимума, 7 выше максимума,
    # а 5 входит в диапазон от 4 до 6.
    with patch("builtins.input", side_effect=["abc", "3", "7", "5"]):
        assert ask_movie_id(max_id=6, min_id=4) == 5


# Проверяем, что Enter отменяет выбор фильма.
def test_cancel_movie_id():
    with patch("builtins.input", return_value=""):
        assert ask_movie_id(max_id=6, min_id=4) is None


# Проверяем, что функция возвращает минимальный ID.
def test_id_min():
    # MagicMock имитирует соединение с БД и запоминает вызовы методов.
    conn = MagicMock()

    # Это курсор, который получит переменная cursor внутри
    # конструкции with conn.cursor() as cursor.
    cursor = conn.cursor.return_value.__enter__.return_value

    # fetchone() возвращает строку результата как кортеж.
    # Запятая в (4,) нужна, чтобы получился кортеж из одного элемента.
    cursor.fetchone.return_value = (4,)

    assert id_min(conn) == 4

    # call_count показывает, сколько раз вызвали fetchone().
    assert cursor.fetchone.call_count == 1


# Проверяем, что функция возвращает максимальный ID.
def test_id_max():
    conn = MagicMock()
    cursor = conn.cursor.return_value.__enter__.return_value

    # Имитируем результат SELECT MAX(id) для каталога с максимальным ID 6.
    cursor.fetchone.return_value = (6,)

    assert id_max(conn) == 6
    assert cursor.fetchone.call_count == 1


# Проверяем результат для пустого каталога.
def test_id_max_empty_catalogue():
    conn = MagicMock()
    cursor = conn.cursor.return_value.__enter__.return_value

    # MAX(id) на пустой таблице даёт одну строку со значением NULL.
    # В Python эта строка выглядит как кортеж (None,).
    cursor.fetchone.return_value = (None,)

    assert id_max(conn) is None


# Проверяем, какой SQL-запрос и какие параметры передаёт save_movie().
def test_save_movie():
    conn = MagicMock()
    cursor = conn.cursor.return_value.__enter__.return_value

    # SimpleNamespace создаёт простой объект с указанными атрибутами.
    # Для этого теста достаточно полей, которые читает save_movie().
    movie = SimpleNamespace(
        name="Alien 3",
        release_date=1992,
        genre=["horror", "thriller"],
        director="David Fincher",
    )

    save_movie(conn, movie)

    assert cursor.execute.call_count == 1

    # call_args хранит последний вызов execute(), а .args — его
    # позиционные аргументы. Здесь это SQL-запрос и кортеж параметров.
    query, parameters = cursor.execute.call_args.args

    # Проверяем команду INSERT, четыре места для параметров и их порядок.
    assert "INSERT INTO movies" in query
    assert query.count("%s") == 4
    assert parameters == ("Alien 3", 1992, ["horror", "thriller"], "David Fincher")