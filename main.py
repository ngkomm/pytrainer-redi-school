# ==========================================
# IMPORTS
# Import required modules and functions
# ==========================================

from trainer import start_training
from results import load_results, display_results


# ==========================================
# MAIN MENU
# Displays the main menu and handles user choices
# ==========================================

# Display the main menu and handle user choices
def main():

    while True:
        print("==============================")
        print("         PYTRAINER")
        print("==============================")
        print("Welcome to your Python learning app!")

        print("\n1. Start Training")
        print("2. View Results History")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            start_training()

        elif choice == "2":
            history = load_results()
            display_results(history)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


main()