
# Import classes from the five Python files
from tp02_1_greeting import Greeting
from tp02_2_rectangle import Rectangle
from tp02_3_equation import EquationCalculator
from tp02_4_hundreds_counter import HundredsCounter
from tp02_5_lucky_number import LuckyNumberGame


def display_menu():
    """Display the main menu."""
    print("\n========== TP02 Python OOP ==========")
    print("1. Greeting")
    print("2. Rectangle")
    print("3. Equation Calculator")
    print("4. Hundreds Counter")
    print("5. Cheater Game")
    print("0. Exit")
    print("=====================================")


def main():
    """Control the menu-driven application."""

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        # Option 0: Exit
        if choice == "0":
            print("Thank you for using the program. Goodbye!")
            break

        # Option 1: Greeting
        elif choice == "1":
            try:
                name = input("Enter your name: ").strip()

                greeting = Greeting(name)
                greeting.say_hello()

            except ValueError as error:
                print("Error:", error)

        # Option 2: Rectangle
        elif choice == "2":
            try:
                width = float(input("Enter the width: "))
                height = float(input("Enter the height: "))

                rectangle = Rectangle(width, height)
                rectangle.display()

            except ValueError as error:
                print("Error:", error)

        # Option 3: Equation Calculator
        elif choice == "3":
            try:
                y = float(input("Enter a value of y: "))
                z = float(input("Enter a value of z: "))

                calculator = EquationCalculator(y, z)
                calculator.display_result()

            except ValueError as error:
                print("Error:", error)

        # Option 4: Hundreds Counter
        elif choice == "4":
            try:
                number = int(input("Enter a non-negative integer: "))

                counter = HundredsCounter(number)
                result = counter.count_hundreds()

                print("Complete hundreds:", result)

            except ValueError as error:
                print("Error:", error)

        # Option 5: Cheater Game
        elif choice == "5":
            try:
                number = int(input("Enter an integer: "))

                game = LuckyNumberGame(number)
                result = game.get_result()

                print("Your lucky number is:", result)

            except ValueError as error:
                print("Error:", error)

        # Invalid menu option
        else:
            print("Invalid choice! Please select a number from 0 to 5.")


if __name__ == "__main__":
    main()

print(__name__)