import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",   # change your password
        database="expense_db"
    )
    return conn