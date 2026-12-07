#pip install mysql-connector-python
import mysql.connector

class Database:
    def __init__(self):
        self.conn=mysql.connector.connect(
            host='localhost',
            user='root',
            password='goookul8393#',
            database='software_training_institute'
        )
        self.cursor=self.conn.cursor(dictionary=True)

    def close_connection(self):
        self.cursor.close()
        self.conn.close()