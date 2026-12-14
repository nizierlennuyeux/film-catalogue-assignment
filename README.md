# Film Catalogue

Консольная программа для ведения личного каталога фильмов.
Позволяет добавлять и удалять фильмы, выставлять оценки,
оставлять заметки, создавать подборки и просматривать
статистику коллекции. Данные хранятся в PostgreSQL.

## Команда и роли

| Участник | Роль | Ветка | Основные задачи |
|----------|------|-------|-----------------|
| Павлов Н. | Тимлид | main | Архитектура, разработка программы, интеграция, README |
| Максимова Е. | Обработка пользовательского ввода | feature/options | main_functions.py |
| Коломыцева И. | Тестировщик | feature/test | test_connection.py, test_main_functions.py |

## Как запустить проект

1. Склонируйте репозиторий.

```bash
git clone https://github.com/nizierlennuyeux/film-catalogue-assignment.git
cd film-catalogue-assignment
```

2. Создайте виртуальное окружение.

```bash
python -m venv .venv
```

3. Активируйте виртуальное окружение.

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

4. Установите зависимости.

```bash
pip install -r requirements.txt
```

5. Настройте PostgreSQL по инструкции ниже.

6. Запустите программу.

```bash
python main.py
```

## Настройка PostgreSQL

1. Откройте pgAdmin и подключитесь к локальному серверу.
2. Создайте базу данных с названием `film_catalogue`.
3. Откройте Query Tool для созданной базы данных.
4. Выполните SQL-запрос из файла [schema.sql](schema.sql).

Параметры подключения:

- Сервер: `localhost`
- Пользователь: `postgres`
- База данных: `film_catalogue`

Пароль берётся из переменной окружения `PGPASSWORD`.
Если переменная отсутствует, программа запросит пароль при запуске.

По умолчанию программа подключается к PostgreSQL через порт 5432.
Если сервер использует другой порт, укажите его в переменной
окружения PGPORT перед запуском программы.

Пример для PowerShell:

```bash
    $env:PGPORT = "5433"
    python main.py
```

## Технологии и модули

- Python 3
- PostgreSQL
- psycopg2 — подключение к базе данных
- csv — импорт и экспорт фильмов
- os — работа с переменными окружения
- getpass — скрытый ввод пароля
- pytest — тестирование
- unittest.mock и types — создание объектов для тестирования

## Структура репозитория

```text
film-catalogue-assignment/
├── README.md               # Описание проекта
├── requirements.txt        # Зависимости
├── .gitignore              # Исключения для Git
├── main.py                 # Точка входа
├── database.py             # Подключение к PostgreSQL
├── classes.py              # Классы Movie, Catalogue и Math
├── main_functions.py       # Вспомогательные функции
├── menu_options.py         # Обработчики команд меню
├── ui.py                   # Консольное меню
├── schema.sql              # Создание таблицы movies
├── movies.csv              # Тестовые данные
├── test_connection.py      # Проверка подключения к БД
└── test_main_functions.py  # Тесты основных функций
```

## Тестирование

Установите pytest и запустите тесты:

```bash
pip install pytest
python -m pytest modules/test_main_functions.py
python -m modules.test_connection
```

Для проверки подключения к PostgreSQL:

```bash
python test_connection.py
```
