import mysql.connector                        

myconn = mysql.connector.connect(
    host="localhost",
    db="presidents",
    user="scripts",
    passwd="scripts",
)

cur = myconn.cursor(dictionary=True)

# select first name, last name from all presidents
num_recs = cur.execute('''
    select lastname as ln, firstname
    from presidents
''')


for row in cur:
    print(row['firstname'], row['ln'])
print()


