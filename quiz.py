import random
from string import ascii_uppercase as chars

# Asks the question, and gets the User's answer
def get_user_ans(question:str, question_data:dict) -> str:
    print(question+"\n")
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
    elif user_ans == "":
        print("Question Skipped")
    else:
        print(f"Incorrect, the correct answer was: {ans}")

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

        detect_correctness(get_user_ans(question, question_data), answer)



# Temp data, will be replaced later
load_data = {
    "What is 1+1": {
        "ans": 0,
        "answers": [
            "2",
            "11",
            "12",
            "1"
        ]
    },
    "What is 5 x 6": {
        "ans": 2,
        "answers": [
            "25",
            "35",
            "30",
            "56"
        ]
    },
    "What is the capital of France": {
        "ans": 1,
        "answers": [
            "London",
            "Paris",
            "Berlin",
            "Madrid"
        ]
    }
}

# Creates the Flashcard Quiz, and adds data
quiz = FlashcardQuiz(load_data)

# Generates a random question
quiz.random_question()