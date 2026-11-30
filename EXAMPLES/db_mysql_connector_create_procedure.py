import mysql.connector                        

# pymysql can't execute multiple statements, so we execute one at a time
sql_statements = [
    """DROP PROCEDURE IF EXISTS `pres_full_name`;""",
    """
    CREATE PROCEDURE pres_full_name (IN num int)
    BEGIN
      select concat(firstname, ' ', lastname)
      from presidents
      where num = termnum;
    END
    """,
]

my_conn = mysql.connector.connect(
    host="localhost",
    db="presidents",
    user="scripts",
    passwd="scripts",
)
my_cursor = my_conn.cursor()

for sql_statement in sql_statements:
    my_cursor.execute(sql_statement)
