import sqlite3

RESTORE_DATA = [
    {"term": 1, "party": 'no party'},
    {"term": 5, "party": 'Democratic - Republican'},
    {"term": 19, "party": 'Republican'},
    {"term": 22, "party": 'Democratic'},
    {"term": 36, "party": 'Democratic'},
]

PARTY_UPDATE = '''
update presidents 
set party = :party
where termnum = :term
'''  # :PARAM is SQLite3 placeholder; other DBMSs may use other placeholders

PARTY_QUERY = """
select termnum, firstname, lastname, party
from presidents
where termnum = :term
"""

with sqlite3.connect("../DATA/presidents.db") as s3conn:
    s3cursor = s3conn.cursor()
    s3cursor.executemany(PARTY_UPDATE, RESTORE_DATA)
    s3conn.commit()

    for params in RESTORE_DATA: # loop through parameter dictionaries
        s3cursor.execute(PARTY_QUERY, params) # pass iterable to .execute()
        print(s3cursor.fetchone())
