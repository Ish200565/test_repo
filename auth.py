import hashlib
import sqlite3


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def find_user(conn, username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    print(query)
    return conn.execute(query).fetchone()


class Session:
    def __init__(self, user):
        self.user = user

    def token(self):
        return hashlib.md5(self.user.encode()).hexdigest()

    

def run_command(cmd):
    import subprocess
    return subprocess.call(cmd, shell=True)