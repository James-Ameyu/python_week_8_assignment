import random


# Tool 1: Manages a live list of tasks so the user can add, view, and remove items during the session.
def todo_list_tool(tasks):
    print("\n--- To-Do List Manager ---")
    while True:
        print("\n1. View tasks")
        print("2. Add a task")
        print("3. Remove a task by number")
        print("4. Back to main menu")
        action = input("Choose an option (1-4): ").strip()

        if action == "1":
            if not tasks:
                print("Your to-do list is currently empty.")
            else:
                print("Your Tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"  {index}. {task}")
        elif action == "2":
            new_task = input("Enter a new task: ").strip()
            if new_task:
                tasks.append(new_task)
                print(f"Added '{new_task}'! Total tasks: {len(tasks)}")
            else:
                print("Task cannot be blank — nothing was added.")
        elif action == "3":
            if not tasks:
                print("No tasks to remove.")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"  {index}. {task}")
                choice = input("Enter the task number to remove: ").strip()
                if choice.isdigit():
                    num = int(choice)
                    if 1 <= num <= len(tasks):
                        removed = tasks.pop(num - 1)
                        print(f"Removed '{removed}'. Remaining tasks: {len(tasks)}")
                    else:
                        print(f"Please enter a number between 1 and {len(tasks)}.")
                else:
                    print("That wasn't a valid number.")
        elif action == "4":
            print("Returning to the main menu...")
            break
        else:
            print("Invalid choice. Please pick a number from 1 to 4.")


# Tool 2: Runs a guessing game loop with hints until the user guesses the secret number or uses all tries.
def number_guessing_tool():
    print("\n--- Number Guessing Game ---")
    secret_number = random.randint(1, 20)
    max_attempts = 5
    attempts_used = 0

    print(f"I'm thinking of a number between 1 and 20. You have {max_attempts} tries!")

    while attempts_used < max_attempts:
        guess_input = input(f"Attempt {attempts_used + 1}/{max_attempts} — Your guess: ").strip()

        if not guess_input.isdigit():
            print("Please enter a whole number between 1 and 20.")
            continue

        guess = int(guess_input)
        attempts_used += 1

        if guess == secret_number:
            print(f"Nice job! You guessed {secret_number} in {attempts_used} try/tries!")
            return
        elif guess < secret_number:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number.")

    print(f"Out of tries! The secret number was {secret_number}. Better luck next time!")


# Tool 3: Evaluates a numeric score (0-100) using conditionals and prints a letter grade with feedback.
def grade_evaluator_tool():
    print("\n--- Grade & Score Evaluator ---")
    raw_score = input("Enter a score from 0 to 100: ").strip()

    try:
        score = float(raw_score)
    except ValueError:
        print(f"'{raw_score}' is not a valid number.")
        return

    if score < 0 or score > 100:
        print(f"Score {score} is out of range. Please enter a value between 0 and 100.")
        return

    if score >= 80:
        grade = "A"
        note = "Excellent work — you've mastered this material!"
    elif score >= 70:
        grade = "B"
        note = "Strong performance — keep up the steady momentum!"
    elif score >= 60:
        grade = "C"
        note = "Solid pass — a little extra practice will push it higher."
    elif score >= 50:
        grade = "D"
        note = "You passed, but reviewing the core concepts is recommended."
    else:
        grade = "F"
        note = "Don't be discouraged — revisit the lessons and try again."

    print(f"Score: {score:.1f} | Grade: {grade} — {note}")


def show_menu():
    print("\n=== PERSONAL MINI-TOOLKIT ===")
    print("1. To-Do List Manager")
    print("2. Number Guessing Game")
    print("3. Grade & Score Evaluator")
    print("4. Quit")


def main():
    print("Welcome to your Personal Mini-Toolkit! Let's get things done.")
    session_tasks = []

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            todo_list_tool(session_tasks)
        elif choice == "2":
            number_guessing_tool()
        elif choice == "3":
            grade_evaluator_tool()
        elif choice == "4":
            print("Thanks for using the Personal Mini-Toolkit. Goodbye and happy coding!")
            break
        else:
            print(f"'{choice}' is not a valid menu option. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()