import sqlite3

connection = sqlite3.connect("accounting.db")                     #connects to the db file


cursor = connection.cursor()                                   #writes in the db

