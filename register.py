from db import get_connection

db = get_connection()
cursor = db.cursor()

print("=== USER REGISTRATION ===")
username = input("Username: ")
password = input("Password: ")

try:
    sql = "INSERT INTO users (username, password) VALUES (%s, %s)"
    cursor.execute(sql, (username, password))
    db.commit()
    print("Registration successful ✅")
except:
    print("Username already exists ❌")

db.close()
