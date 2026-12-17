import pymysql
from getpass import getpass

password = getpass("MySQL password: ")

for port in (3306, 3307):
    try:
        pymysql.connect(host="localhost", port=port,
                        user="adinsights_user", password=password,
                        database="adinsights").close()
        print(port, "SUCCESS")
    except Exception as e:
        print(port, "FAILED:", e)