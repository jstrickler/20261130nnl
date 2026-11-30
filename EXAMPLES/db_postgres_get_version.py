import psycopg

pg_conn = psycopg.connect(
    host="localhost",
    dbname="postgres",
    user="postgres",
    password='scripts',
)
pg_cursor = pg_conn.cursor()

print(pg_cursor.execute('''
select version()
''').fetchone())

pg_conn.close()

