# main.py

# Import functions from assistant.py
from professor_assistant import read_question_bank, write_exam


# Main function
def main():

    # Welcome message
    print("Welcome to Professor Assistant Version 1.0.")

    # Ask for professor name
    name = input("Please Enter Your Name: ")

    # Greeting message
    print(
        "Hello Professor",
        name + ", I am here to help you create exams from a question bank."
    )

    # Keep running until user chooses to quit
    while True:

        # Ask whether to create an exam
        choice = input(
            "Do you want me to help you create an exam "
            "(Yes to proceed | No to quit the program)? "
        )

        # Create exam if user enters yes
        if choice.lower() == "yes":

            # Get question bank file path
            path = input("Please Enter the Path to the Question Bank: ")

            # Read questions and answers
            questions, answers = read_question_bank(path)

            # Check if file was loaded successfully
            if len(questions) > 0:

                print("Question bank loaded successfully.")

                # Ask how many questions to include
                total = int(
                    input(
                        "How many question-answer pairs do you want in the exam? "
                    )
                )

                # Ask where to save the exam
                output_file = input(
                    "Where do you want to save your exam? "
                )

                # Generate and save exam
                write_exam(
                    questions,
                    answers,
                    total,
                    output_file
                )

                print(
                    "Congratulations Professor",
                    name + ". Your exam is saved in",
                    output_file + "."
                )

            # File not found
            else:
                print("Question bank file not found.")

        # Exit program
        else:
            print(
                "Thank you Professor",
                name + ". Have a good day!"
            )
            break


# Run main function
if __name__ == "__main__":
    main()