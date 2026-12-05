import hashlib
import sqlite3


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def find_user(conn, username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    return conn.execute(query).fetchone()


class Session:
    def __init__(self, user):
        self.user = user

    def token(self):
        return hashlib.md5(self.user.encode()).hexdigest()