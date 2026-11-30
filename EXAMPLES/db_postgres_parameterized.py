import psycopg


# list of one-element tuples -- each tuple provides parameters for
# a SQL statement. 
TERMS_TO_UPDATE = [(1,), (5,), (19,), (22,), (36,)]

PARTY_UPDATE = '''
update presidents 
set party = 'SURPRISE!'
where termnum = %s
'''  # ? is SQLite3 placeholder for SQL statement parameter; different DBMSs use different placeholders

PARTY_QUERY = """
select termnum, firstname, lastname, party
from presidents
where termnum = %s
"""

pg_conn = psycopg.connect(
    host="localhost",
    dbname="postgres",
    user="postgres",
    password='scripts',
)
pg_cursor = pg_conn.cursor()

    # second argument to executemany() is iterable of parameters
    # each parameter is an iterable of values to fill in the placeholdelrs
pg_cursor.executemany(PARTY_UPDATE, TERMS_TO_UPDATE) 

for param in TERMS_TO_UPDATE:
    term = param[0]
    pg_cursor.execute(PARTY_QUERY, (term,))
    print(pg_cursor.fetchone())

pg_cursor.close()
pg_conn.close()