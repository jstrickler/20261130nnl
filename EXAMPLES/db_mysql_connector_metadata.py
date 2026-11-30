from pprint import pprint
import mysql.connector                        

TABLE_QUERY = '''select * from presidents where termnum=1'''

with  mysql.connector.connect(
        host="localhost",
        db="presidents",
        user="scripts",
        passwd="scripts",
) as conn:
    with conn.cursor() as cursor:
        cursor.execute(TABLE_QUERY)
        cursor.fetchone()
        pprint(cursor.description)
        print()
        column_names = [column_data[0] for column_data in cursor.description]
        pprint(column_names)



