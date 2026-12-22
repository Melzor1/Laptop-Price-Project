import os
import mysql.connector
from dotenv import load_dotenv

# Load the user and password from the .env file
load_dotenv()


class PredictionDataObject:

    def __init__(self):
        # Connect to MySQL database
        self.conn = mysql.connector.connect(
            host="localhost",
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database="laptops"
        )

        self.cursor = self.conn.cursor(dictionary=True)

    # CREATE: Save a request and its prediction
    def create(self, ram, weight, inches, ssd, touch, predicted_price):

        sql = """
        INSERT INTO predictions (ram, weight, inches, ssd, touch, predicted_price)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (ram, weight, inches, ssd, touch, predicted_price)

        self.cursor.execute(sql, values)
        self.conn.commit()

        print("Prediction saved successfully!")

    # READ: Get all saved predictions
    def get_all(self):

        sql = "SELECT * FROM predictions"

        self.cursor.execute(sql)

        return self.cursor.fetchall()

    # CLOSE: Close database connection
    def close(self):

        self.cursor.close()
        self.conn.close()