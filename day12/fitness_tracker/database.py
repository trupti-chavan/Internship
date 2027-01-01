import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host = "localhost",
        port = 3306,
        database = "fitness_tracker",
        user = "root",
        password = "abcd"
    )
    return connection

def execute_select_query(query):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(query)
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data

def execute_query(query):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(query)
    connection.commit()
    cursor.close()
    connection.close()
