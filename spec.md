## Project Overview
A command-line Python quiz application with a local login system. The app reads questions from a human-readable JSON file, quizzes users with optional timers and category filtering, and securely tracks scores and performance statistics over time.

## 1. File Structure
* `main.py`: The entry point of the application. Handles the main menu loops and navigates between authentication and the quiz features.
* `auth.py`: Manages user registration, login verification, and password hashing/salting.
* `quiz.py`: Contains the core logic for running the quiz, tracking real-time scores, handling question timers, and skipping categories.
* `data_manager.py`: Handles all file reading/writing. Parses the JSON question bank and manages the encryption/decryption of user score histories.
* `questions.json`: The human-readable file containing the question bank.
* `users.db` (or `.json`): The storage file for registered usernames and their secured, hashed passwords.
* `scores.enc`: The encrypted, non-human-readable file storing user performance history.

## 2. User Authentication
* **Startup:** Users are prompted to either Login or Create a New Account.
* **Account Creation:** * User enters a username and password.
    * The system checks for username uniqueness. If the username exists, prompt the user to try a different one.
    * Empty passwords are not accepted; the user is repeatedly prompted until a valid password is provided.
    * Upon successful creation, the password is hashed and salted, credentials are saved, and the user is routed to the main app menu.
* **Login:**
    * System validates the entered username exists.
    * System hashes the entered password and compares it to the stored hash.
    * Appropriate error messages ("Username does not exist" or "Incorrect password") are displayed for invalid attempts.

## 3. Question Bank Format
Questions are stored in a human-readable `questions.json` file for easy modification. The schema includes the following fields: `question`, `type` (multiple_choice, multiple_response, true_false, short_answer), `options` (if applicable), `answer`, `category`, and `timed` (integer representing seconds allowed).

## 4. Main App & Quiz Flow
* **Dashboard:** After login, users choose to either "Take a Quiz" or "View Past Records".
* **Taking the Quiz:**
    * Questions are presented sequentially.
    * Users have an option to reject a question's category. If selected, no future questions from that category will appear in the current session.
    * **Timers:** If a question has a `timed` field, a countdown runs. If time expires before an answer is submitted, the user receives a zero for that question and the app advances to the next.
    * **Real-time Feedback:** After every question, the user is informed if they were correct/incorrect and shown their running score.
* **Post-Quiz:**
    * The app displays the final score and total time taken.
    * The results are encrypted and saved to the user's secure score history file.

## 5. Security Requirements
* **Passwords:** Passwords must never be stored in plain text. They must be secured using a strong hashing algorithm with a salt (e.g., `bcrypt` or `hashlib.pbkdf2_hmac`).
* **Data Storage:** Score histories must be secured using symmetric encryption (e.g., `cryptography.fernet`) to ensure the local save files are not human-readable or easily tamperable.

## 6. Error Handling
The application must not crash due to expected user errors or environment issues. 
* **Case 1 - Missing Data File:** If `questions.json` is missing or corrupted, catch the `FileNotFoundError` or `JSONDecodeError`. Display a friendly error message ("Error: Question bank could not be loaded") and return the user to the main menu instead of crashing.
* **Case 2 - Invalid Quiz Input:** If a user enters an invalid option (e.g., typing "Z" when the options are A, B, C, D, or typing text when a number is expected), catch the input error. Prompt the user with "Invalid input, please try again" without penalizing their score or skipping the question.
* **Case 3 - Missing Encryption Key/Corrupted Score File:** If the score history file exists but cannot be decrypted (e.g., it was tampered with), catch the decryption error, alert the user that the save file is corrupted, and offer to start a fresh save file.

## 7. Acceptance Criteria
1. User can successfully register a new account, and their password is saved purely as a salted hash (not plain text).
2. User can log in with correct credentials and is blocked with appropriate error messages when using incorrect credentials.
3. The app successfully parses `questions.json` and accurately displays questions based on their specific type (multiple-choice, true/false, etc.).
4. Timed questions strictly enforce their limits, automatically scoring a zero and advancing the quiz if the user fails to answer in time.
5. The "skip category" feature works; once a user chooses to ignore a category, no further questions from that category appear in the session.
6. The application calculates and displays the user's score in real-time and provides an accurate final summary of score and time used.
7. Post-quiz score data is successfully encrypted and written to local storage, and can be correctly decrypted and viewed by the user via the "View Past Records" menu.
8. The app gracefully catches invalid keyboard inputs and missing local files without crashing the Python script.