import json
import os


def load_questions():
    """
    Load interview questions from the JSON file.
    """

    current_dir = os.path.dirname(__file__)

    data_path = os.path.join(
    current_dir,
    "..",
    "..",
    "data",
    "python_questions.json"
)

    with open(data_path, "r") as file:
        questions = json.load(file)

    return questions


def get_questions():
    """
    Return all interview questions.
    """

    return load_questions()


def get_question(index):
    """
    Return a single question based on its index.
    """

    questions = load_questions()

    if 0 <= index < len(questions):
        return questions[index]

    return None