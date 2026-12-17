
from database import get_connection

try:
    connection = get_connection()
    print("Successfully connected to MySQL!")

    connection.close()

except Exception as error:
    print("Database connection failed:")
    print(error)
