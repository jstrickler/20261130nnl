import mysql.connector                        

myconn = mysql.connector.connect(
    host="localhost",
    db="presidents",
    user="scripts",
    passwd="scripts",
)

cur = myconn.cursor()

# call the stored proc
cur.execute('call pres_full_name(16)')
print(cur.fetchall())

cur.close()
myconn.close()
