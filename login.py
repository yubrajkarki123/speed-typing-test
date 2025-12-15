from db import get_connection

db = get_connection()
cursor = db.cursor()

print("=== USER LOGIN ===")
username = input("Username: ")
password = input("Password: ")

sql = "SELECT id FROM users WHERE username=%s AND password=%s"
cursor.execute(sql, (username, password))
user = cursor.fetchone()

if user:
    print("Login successful ✅")
    user_id = user[0]
else:
    print("Invalid username or password ❌")
    user_id = None

db.close()
