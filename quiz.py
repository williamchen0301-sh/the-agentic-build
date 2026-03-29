import time
import threading
from data_manager import DataManager

class Quiz:
    def __init__(self, username, data_manager):
        self.username = username
        self.data_manager = data_manager
        self.questions = []
        self.score = 0
        self.skipped_categories = set()
        self.total_time = 0

    def run(self):
        try:
            self.questions = self.data_manager.load_questions()
        except Exception as e:
            print(str(e))
            return
        self.score = 0
        self.skipped_categories = set()
        self.total_time = 0
        start_time = time.time()
        for q in self.questions:
            if q['category'] in self.skipped_categories:
                continue
            print(f"\nCategory: {q['category']}")
            print(q['question'])
            if 'options' in q:
                for idx, opt in enumerate(q['options']):
                    print(f"{chr(65+idx)}) {opt}")
            skip = input("Skip this category? (y/n): ").strip().lower()
            if skip == 'y':
                self.skipped_categories.add(q['category'])
                continue
            timed = q.get('timed', 0)
            answer = None
            if timed:
                answer = self._timed_input("Your answer: ", timed)
                if answer is None:
                    print("Time's up! No answer submitted.")
                    correct = False
                else:
                    correct = self._check_answer(q, answer)
            else:
                answer = input("Your answer: ")
                correct = self._check_answer(q, answer)
            if correct:
                self.score += 1
                print("Correct!")
            else:
                print("Incorrect.")
            print(f"Current score: {self.score}/{self.questions.index(q)+1}")
        self.total_time = int(time.time() - start_time)
        print(f"\nQuiz complete! Final score: {self.score}/{len(self.questions)}")
        print(f"Total time: {self.total_time} seconds")
        self.data_manager.save_score(self.username, {
            'score': self.score,
            'total': len(self.questions),
            'time': self.total_time
        })

    def _timed_input(self, prompt, timeout):
        result = [None]
        def get_input():
            try:
                result[0] = input(prompt)
            except Exception:
                result[0] = None
        thread = threading.Thread(target=get_input)
        thread.daemon = True
        thread.start()
        thread.join(timeout)
        if thread.is_alive():
            return None
        return result[0]

    def _check_answer(self, q, answer):
        if q['type'] == 'multiple_choice':
            return answer.strip().upper() == q['answer']
        elif q['type'] == 'single_choice':
            try:
                idx = int(answer) if answer.isdigit() else ord(answer.upper())-65
                return idx == q['answer']
            except Exception:
                print("Invalid input, please try again")
                return False
        elif q['type'] == 'true_false':
            return str(q['answer']).lower() == answer.strip().lower()
        elif q['type'] == 'short_answer':
            return q['answer'].strip().lower() == answer.strip().lower()
        return False
