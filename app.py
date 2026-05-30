import sqlite3
import hashlib

def get_user(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = ?"
    cursor.execute(query, (user_id,))
    return cursor.fetchall()

def store_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def calculate_stats(numbers):
    avg = sum(numbers) / len(numbers)
    return avg

def search_users(users, name):
    for user in users:
        if user['name'] == name:
            return user
    return None
