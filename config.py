import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin123",
        database="ai_career_db"
    )
    return connection