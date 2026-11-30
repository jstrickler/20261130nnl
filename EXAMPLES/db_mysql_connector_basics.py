import mysql.connector
                        
with mysql.connector.connect(
        host="localhost",
        db="presidents",
        user="scripts",
        passwd="scripts",
) as myconn:
    with myconn.cursor() as mycursor:

        # select specified columns from all presidents
        row_count = mycursor.execute("""
        SELECT termnum, firstname, lastname, party
        FROM presidents
        """)  # execute a SQL statement

        print(f"{row_count} rows in result set\n")

        for term, firstname, lastname, party in mycursor:
            print(f"{term:2d} {firstname:25} {lastname:20} {party}")
        print()

