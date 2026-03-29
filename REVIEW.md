# Code Review: Python Quiz Application

## Review Date: March 29, 2026

---

1. **[PASS] User Registration & Password Hashing**  
   - File: [auth.py](auth.py#L1-L50)  
   - Passwords are hashed with bcrypt and salted before storage. No plain text passwords are saved.

2. **[PASS] Login & Error Messages**  
   - File: [auth.py](auth.py#L1-L50), [main.py](main.py#L1-L100)  
   - Login checks for username existence and validates password hash. Clear error messages for non-existent users and incorrect passwords.

3. **[PASS] Question Parsing & Display**  
   - File: [quiz.py](quiz.py#L1-L100), [data_manager.py](data_manager.py#L1-L50), [questions.json](questions.json#L1-L50)  
   - Questions are loaded from JSON and displayed according to their type (multiple_choice, multiple_response, true_false, short_answer). Options and answers are handled per type.

4. **[PASS] Timed Questions**  
   - File: [quiz.py](quiz.py#L1-L100)  
   - Timed questions use a thread to enforce time limits. If time expires, the answer is marked as missed and the quiz advances.

5. **[PASS] Skip Category Feature**  
   - File: [quiz.py](quiz.py#L1-L100)  
   - Users can skip categories, and all subsequent questions from that category are ignored in the session.

6. **[PASS] Real-time & Final Score Display**  
   - File: [quiz.py](quiz.py#L1-L100)  
   - After each question, the user sees if they were correct and their running score. Final score and total time are shown at the end.

7. **[PASS] Encrypted Score Storage & Retrieval**  
   - File: [data_manager.py](data_manager.py#L1-L50), [main.py](main.py#L1-L100)  
   - Scores are encrypted with Fernet and stored in a non-human-readable file. Decryption is handled for viewing past records.

8. **[PASS] Graceful Error Handling**  
   - File: [data_manager.py](data_manager.py#L1-L50), [main.py](main.py#L1-L100), [quiz.py](quiz.py#L1-L100)  
   - Missing/corrupted question or score files, invalid input, and decryption errors are caught and handled with user-friendly messages.

---

### Additional Findings

9. **[WARN] No users.db, scores.enc, or key.key present**  
   - These files are created at runtime, but their absence may confuse new users. Consider documenting this in a README.

10. **[PASS] Secure Password Handling**  
    - bcrypt is used, which is industry standard.

11. **[PASS] Secure Score Encryption**  
    - Fernet symmetric encryption is used for score files.

12. **[PASS] No Obvious Bugs or Logic Errors**  
    - Core flows are robust and match the spec.

13. **[WARN] Code Quality: Minor Repetition**  
    - The input prompt and error handling for menu choices are repeated in [main.py](main.py#L1-L100) and [quiz.py](quiz.py#L1-L100). Consider refactoring to utility functions for maintainability.

14. **[WARN] Input Validation**  
   - While most invalid inputs are handled, some answer parsing (e.g., for multiple_response) could be more robust to prevent exceptions if the user enters unexpected input.

15. **[PASS] Security: No Unsafe File Handling**  
    - All file operations are wrapped in try/except blocks.

16. **[PASS] No Sensitive Data Leaks**  
    - No sensitive data is printed or logged.

---

**Summary:**  
The application meets all acceptance criteria and implements robust security and error handling. Minor improvements could be made in code organization and input validation, but there are no critical bugs or vulnerabilities.
