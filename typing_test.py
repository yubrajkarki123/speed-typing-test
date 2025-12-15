import time, random
from db import get_connection

sentences = [
    "Python is a powerful programming language",
    "Speed typing improves productivity",
    "Practice makes a person perfect",
    "Learning coding builds logical thinking"
]

db = get_connection()
cursor = db.cursor()

# LOGIN
print("=== LOGIN ===")
username = input("Username: ")
password = input("Password: ")

cursor.execute(
    "SELECT id FROM users WHERE username=%s AND password=%s",
    (username, password)
)
user = cursor.fetchone()

if not user:
    print("Login failed ❌")
    exit()

user_id = user[0]
print("Login successful ✅")

# TYPING TEST
sentence = random.choice(sentences)
print("\nType the following:\n")
print(sentence)

start = time.time()
typed = input("\nStart typing: ")
end = time.time()

time_taken = end - start
words = len(sentence.split())
wpm = int((words / time_taken) * 60)

correct = sum(1 for i in range(min(len(sentence), len(typed))) if sentence[i] == typed[i])
accuracy = (correct / len(sentence)) * 100

print("\n--- RESULT ---")
print("WPM:", wpm)
print("Accuracy:", round(accuracy, 2), "%")

# SAVE RESULT
cursor.execute(
    "INSERT INTO results (user_id, wpm, accuracy) VALUES (%s, %s, %s)",
    (user_id, wpm, accuracy)
)
db.commit()

print("Result saved ✅")
db.close()
