# assistant.py

# Import random module for selecting random questions
import random


# Function to read questions and answers from a file
def read_question_bank(path):

    # Lists to store questions and answers
    questions = []
    answers = []

    try:
        # Open question bank file
        with open(path, "r") as file:
            lines = file.readlines()

        # Read question-answer pairs
        # Assumes every question is followed by its answer
        for i in range(0, len(lines), 2):
            questions.append(lines[i].strip())
            answers.append(lines[i + 1].strip())

        return questions, answers

    # Return empty lists if file is not found
    except FileNotFoundError:
        return [], []


# Function to create and save an exam
def write_exam(questions, answers, total, output_file):

    # Store selected question indexes
    selected = []

    # Randomly select questions without duplicates
    while len(selected) < total:

        # Generate random index
        index = random.randint(0, len(questions) - 1)

        # Add only if not already selected
        if index not in selected:
            selected.append(index)

    # Create output file
    with open(output_file, "w") as file:

        # Write selected questions and answers
        for i in selected:
            file.write("Question: " + questions[i] + "\n")
            file.write("Answer: " + answers[i] + "\n\n")

    file.close()
