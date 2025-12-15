from db import get_connection

db = get_connection()
cursor = db.cursor()

print("=== LEADERBOARD (TOP 5) ===")

sql = """
SELECT users.username, MAX(results.wpm) AS best_wpm
FROM results
JOIN users ON users.id = results.user_id
GROUP BY users.username
ORDER BY best_wpm DESC
LIMIT 5
"""

cursor.execute(sql)
results = cursor.fetchall()

rank = 1
for user, wpm in results:
    print(f"{rank}. {user} - {wpm} WPM")
    rank += 1

db.close()
