import mysql.connector
def connect_database():
    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Sahil@123",
        database="smart_agriculture"
    )
    
    return db;