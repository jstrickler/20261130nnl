#!/usr/bin/python3
from typing import Any
from pathlib import Path

class MakePresidentDatabases:
    SQL = {
        'common': {
            'drop_table': "drop table if exists presidents",
        },
        'sqlite3': {
            'create_table': """
                create table presidents (
                    termnum integer primary key,
                    lastname varchar(32),
                    firstname varchar(64),
                    termstart date,
                    termend date,
                    birthplace varchar(128),
                    birthstate varchar(32),
                    birthdate date,
                    deathdate date,
                    party varchar(32)
                )
            """,
            'insert_row': """
                insert into presidents (
                    termnum, lastname, firstname, birthdate, deathdate,
                    birthplace, birthstate, termstart, termend, party
                )
                values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
        },
        'mysql': {
            'create_table': """
                create table presidents (
                    termnum int auto_increment primary key,
                    lastname varchar(32),
                    firstname varchar(64),
                    termstart date,
                    termend date,
                    birthplace varchar(128),
                    birthstate varchar(32),
                    birthdate date,
                    deathdate date,
                    party varchar(32)
                ) auto_increment = 1;
            """,
            'insert_row': """
                insert into presidents (
                    lastname, firstname, birthdate, deathdate,
                    birthplace, birthstate, termstart, termend, party
                )
                values (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,
        },
        'postgres': {
            'create_table': """
                create table presidents (
                    termnum int GENERATED ALWAYS AS IDENTITY (START WITH 1),
                    lastname varchar(32),
                    firstname varchar(64),
                    termstart date,
                    termend date,
                    birthplace varchar(128),
                    birthstate varchar(32),
                    birthdate date,
                    deathdate date,
                    party varchar(32)
                )
            """,
            'insert_row': """
                insert into presidents (
                    lastname, firstname, birthdate, deathdate,
                    birthplace, birthstate, termstart, termend, party
                )
                values (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,
        },
    }

    # ORACLE:  
    # create table presidents (
    #   num int primary key
    #   ...
    # )
    # 
    # needs TO_DATE(...)  (probably)
    #     INSERT INTO presidents
    # (num,lastname,firstname,dstart,dend,birthplace,birthstate,dbirth,ddeath,party)
    # VALUES (1,'Washington','George',TO_DATE('1789/04/30','YYYY/MM/DD'),TO_DATE('1797/03/04','YYYY/MM/DD'),'Westmoreland County','Virginia',TO_DATE('1732/02/22','YYYY/MM/DD'),TO_DATE('1799/12/14','YYYY/MM/DD'),'no party');
        


    def __init__(self):
        self.get_data_folder_path()
        self.read_president_data_from_file()

    def make_president_database_sqlite3(self):
        import sqlite3
        db_path = self.data_folder / 'presidents.db'
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(self.SQL['common']['drop_table'])
            cursor.execute(self.SQL['sqlite3']['create_table'])
            cursor.executemany(self.SQL['sqlite3']['insert_row'],self.president_data)
            conn.commit()
            cursor.close()

    def make_president_database_postgres(self):
        import psycopg
        with psycopg.connect(
                host='localhost',
                dbname='postgres',
                user='postgres',
                password='scripts') as conn:
            cursor = conn.cursor()
            cursor.execute(self.SQL['common']['drop_table'])
            cursor.execute(self.SQL['postgres']['create_table'])
            data = [row[1:] for row in self.president_data]
            cursor.executemany(self.SQL['postgres']['insert_row'],data)
            conn.commit()
            cursor.close()

    def make_president_database_mysql(self):
        import mysql.connector
        with mysql.connector.connect(
                host='localhost',
                db='presidents',
                user='scripts',
                password='scripts') as conn:
            cursor = conn.cursor()
            cursor.execute(self.SQL['common']['drop_table'])
            cursor.execute(self.SQL['mysql']['create_table'])
            data = [row[1:] for row in self.president_data]
            cursor.executemany(self.SQL['mysql']['insert_row'],data)
            conn.commit()
            cursor.close()

    def read_president_data_from_file(self):
        self.president_data = []
        data_file = self.data_folder / 'presidents.txt'
        with open (data_file) as presidents_in:
            for line in presidents_in:
                fields: list[Any] = line.rstrip().split(':')
                for index in 4, 8: # deathdate, termend
                    if fields[index] in ('', 'NONE'):
                        fields[index] = None
                    fields[0] = int(fields[0])
                self.president_data.append(fields)

    def get_data_folder_path(self):
        self.data_folder = Path(__file__).parent.parent / 'DATA'
        print(f"{self.data_folder = }")
        

MENU_PROMPT = """Drop and recreate president database for
    s: SQLite3
    p: Postgres
    m: MySQL
    a: ALL
    q: quit  
    ==>  """

if __name__ == "__main__":
    mpd = MakePresidentDatabases()

    while True:
        db_methods = []
        menu_choice = input(MENU_PROMPT)
        match menu_choice:
            case "s": 
                db_methods.append(mpd.make_president_database_sqlite3)
                break
            case "p": 
                db_methods.append(mpd.make_president_database_postgres)
                break
            case "m": 
                db_methods.append(mpd.make_president_database_mysql)
                break
            case "a":
                db_methods.extend((
                    mpd.make_president_database_sqlite3,
                    mpd.make_president_database_postgres,
                    mpd.make_president_database_mysql,
                ))
                break

            case "q": break
            case _: print("Please enter s, p, m, a, or q")

    for db_method in db_methods:
        db_method()
