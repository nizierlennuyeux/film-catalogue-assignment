import psycopg2

conn = psycopg2.connect(
    dbname="film_catalogue",
    user="postgres",
    password="",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

cur.execute("SELECT name, genre FROM movies")
print(cur.fetchone())