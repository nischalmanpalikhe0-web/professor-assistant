# ------------------------------------
# Professor Assistant - Answer Checker
# ------------------------------------

# Read question bank
# format:
# Question
# Answer
def read_question_bank(file_path):

    answers = {}

    with open(file_path, "r") as file:

        lines = []

        for line in file:
            line = line.strip()

            if line != "":
                lines.append(line)

        # question + answer pair
        for i in range(0, len(lines), 2):

            if i + 1 < len(lines):

                question = lines[i]
                answer = lines[i + 1]

                answers[question] = answer.lower()

    return answers


# Read student file
# format:
# Question: ....
# Answer: ....
def read_midterm(file_path):

    answers = {}

    question = ""

    with open(file_path, "r") as file:

        for line in file:

            line = line.strip()

            if line.startswith("Question:"):

                question = line.replace("Question:", "").strip()

            elif line.startswith("Answer:"):

                answer = line.replace("Answer:", "").strip()

                answers[question] = answer.lower()

    return answers


# Compare answers
def check_answers(question_file, midterm_file):

    correct_answers = read_question_bank(question_file)
    student_answers = read_midterm(midterm_file)

    score = 0
    total = len(student_answers)

    print("\n------ Result ------")

    for question in student_answers:

        student_answer = student_answers[question]

        if question in correct_answers:

            if student_answer == correct_answers[question]:

                print("Correct:", question)
                score += 1

            else:

                print("Wrong:", question)
                print("Correct answer:", correct_answers[question])
                print("Your answer:", student_answer)
                print()

        else:

            print("Question not found in question bank:")
            print(question)
            print()

    print("--------------------")
    print("Score:", score, "/", total)


# Main
def main():

    print("Welcome to Professor Assistant - Answer Checker")

    question_file = input("Enter question bank file: ")
    midterm_file = input("Enter student answer file: ")

    check_answers(question_file, midterm_file)


if __name__ == "__main__":
    main()