import random
import json
from string import ascii_uppercase as chars

# Asks the question, and gets the User's answer
def get_user_ans(question:str, question_data:dict) -> str:
    print("\n"+question+"\n")
    for index, ans in enumerate(question_data["answers"]):
        print(f"{chars[index]}) {ans}")

    # Error Handling, Only accepts a valid answer
    ans = None
    while ans == None:
        try:
            user_in = input("Answer: ")
            # Detect if the user's answer is blank
            if user_in != "":
                ans = question_data["answers"][chars.index(user_in.upper())]
            else:
                ans = ""

        except (ValueError, IndexError):
            print("Invalid answer, please try again")

    return ans

# Determines if the answer is correct or not
def detect_correctness(user_ans, ans):
    if user_ans == ans:
        print("Correct!")
        return 1
    elif user_ans == "":
        print("Question Skipped")
        return 0.5
    else:
        print(f"Incorrect, the correct answer was: {ans}")
        return 0

# Set of flashcards
class FlashcardQuiz:
    # Initializes the deck
    def __init__(self,data:dict):
        self.data = data
        self.questions = list(data.keys())

    # Picks a random question
    def random_question(self):
        question = random.choice(self.questions)
        question_data = self.data[question]
        answer = question_data["answers"][question_data["ans"]]

        return detect_correctness(get_user_ans(question, question_data), answer)

    # Plays a selected question
    def play_question(self, question):
        question_data = self.data[question]
        answer = question_data["answers"][question_data["ans"]]

        return detect_correctness(get_user_ans(question, question_data), answer)

    # Play round of questions
    def play_round(self):
        # Shuffle Questions
        shuffled_questions = self.questions
        random.shuffle(shuffled_questions)

        score = 0
        for question in shuffled_questions:
            score += self.play_question(question)

        print(f"Final Score: {score}/{len(self.questions)}")



# Loads JSON Data from questions.json
with open("questions.json", "r") as f:
    load_data = json.load(f)

# Creates the Flashcard Quiz, and adds data
quiz = FlashcardQuiz(load_data)

# Generates a random question
quiz.play_round()