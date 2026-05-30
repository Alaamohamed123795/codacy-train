import sqlite3
import hashlib


def get_user(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    cursor.execute(query)
    return cursor.fetchall()


def store_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def calculate_stats(numbers):
    total = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
    avg = total / len(numbers)
    return avg


def search_users(users, name):
    for i in range(len(users)):
        for j in range(len(users)):
            if users[i]['name'] == name:
                return users[i]
    return None
