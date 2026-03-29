import json
import os
import bcrypt

USERS_FILE = 'users.db'

class AuthManager:
    def __init__(self, users_file=USERS_FILE):
        self.users_file = users_file
        self.users = self._load_users()

    def _load_users(self):
        if not os.path.exists(self.users_file):
            return {}
        with open(self.users_file, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}

    def save_users(self):
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f)

    def register(self, username, password):
        if username in self.users:
            return False, 'Username already exists.'
        if not password:
            return False, 'Password cannot be empty.'
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        self.users[username] = hashed
        self.save_users()
        return True, 'Account created successfully.'

    def login(self, username, password):
        if username not in self.users:
            return False, 'Username does not exist.'
        hashed = self.users[username].encode()
        if bcrypt.checkpw(password.encode(), hashed):
            return True, 'Login successful.'
        else:
            return False, 'Incorrect password.'
