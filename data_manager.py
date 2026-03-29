import json
import os
from cryptography.fernet import Fernet, InvalidToken

QUESTIONS_FILE = 'questions.json'
SCORES_FILE = 'scores.enc'
KEY_FILE = 'key.key'

class DataManager:
    def __init__(self, questions_file=QUESTIONS_FILE, scores_file=SCORES_FILE, key_file=KEY_FILE):
        self.questions_file = questions_file
        self.scores_file = scores_file
        self.key_file = key_file
        self.key = self._load_or_create_key()
        self.fernet = Fernet(self.key)

    def _load_or_create_key(self):
        if not os.path.exists(self.key_file):
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as f:
                f.write(key)
            return key
        with open(self.key_file, 'rb') as f:
            return f.read()

    def load_questions(self):
        try:
            with open(self.questions_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError('Error: Question bank could not be loaded')
        except json.JSONDecodeError:
            raise json.JSONDecodeError('Error: Question bank could not be loaded', '', 0)

    def save_score(self, username, score_data):
        all_scores = self.load_scores()
        if username not in all_scores:
            all_scores[username] = []
        all_scores[username].append(score_data)
        data = json.dumps(all_scores).encode()
        enc = self.fernet.encrypt(data)
        with open(self.scores_file, 'wb') as f:
            f.write(enc)

    def load_scores(self):
        if not os.path.exists(self.scores_file):
            return {}
        try:
            with open(self.scores_file, 'rb') as f:
                enc = f.read()
            data = self.fernet.decrypt(enc)
            return json.loads(data.decode())
        except (InvalidToken, json.JSONDecodeError):
            raise InvalidToken('Score file is corrupted or key is missing.')
