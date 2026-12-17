from pathlib import Path

import pymysql
from dotenv import dotenv_values

settings = dotenv_values(Path(__file__).parent.parent / ".env")


def get_connection():
    return pymysql.connect(
        host="localhost",
        port=3307,
        user="adinsights_user",
        password=settings["DB_PASSWORD"],
        database="adinsights",
        cursorclass=pymysql.cursors.DictCursor
    )