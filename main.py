import sys
from auth import AuthManager
from data_manager import DataManager
from quiz import Quiz
from cryptography.fernet import InvalidToken


def main():
    auth = AuthManager()
    data_manager = DataManager()
    print("Welcome to the Quiz App!")
    while True:
        print("\n1. Login\n2. Create Account\n3. Exit")
        choice = input("Select an option: ").strip()
        if choice == '1':
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            success, msg = auth.login(username, password)
            print(msg)
            if success:
                dashboard(username, data_manager)
        elif choice == '2':
            username = input("Choose a username: ").strip()
            while True:
                password = input("Choose a password: ").strip()
                if password:
                    break
                print("Password cannot be empty.")
            success, msg = auth.register(username, password)
            print(msg)
            if success:
                dashboard(username, data_manager)
        elif choice == '3':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid input, please try again.")

def dashboard(username, data_manager):
    while True:
        print(f"\nWelcome, {username}!")
        print("1. Take a Quiz\n2. View Past Records\n3. Logout")
        choice = input("Select an option: ").strip()
        if choice == '1':
            quiz = Quiz(username, data_manager)
            quiz.run()
        elif choice == '2':
            try:
                scores = data_manager.load_scores()
                user_scores = scores.get(username, [])
                if not user_scores:
                    print("No records found.")
                else:
                    for idx, record in enumerate(user_scores, 1):
                        print(f"Attempt {idx}: Score {record['score']}/{record['total']}, Time: {record['time']}s")
            except InvalidToken:
                print("Score file is corrupted or key is missing. Start a fresh save file? (y/n)")
                if input().strip().lower() == 'y':
                    data_manager.save_score(username, {})
        elif choice == '3':
            print("Logging out...")
            break
        else:
            print("Invalid input, please try again.")

if __name__ == '__main__':
    main()
