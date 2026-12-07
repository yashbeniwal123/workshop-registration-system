# main.py - Menu & Main Loop (Member 1)
# This is the main file that runs the program
# It imports functions from all other files

from view import view_workshops, view_registered
from registration import register_participant
from cancellation import cancel_registration, view_waiting_list


def display_menu():
    print("\n========================================")
    print("       WORKSHOP REGISTRATION SYSTEM")
    print("========================================")
    print("1. View Available Workshops")
    print("2. Register for a Workshop")
    print("3. Cancel Registration")
    print("4. View Registered Participants")
    print("5. View Waiting List")
    print("6. Exit")
    print("========================================")


def main():

    while True:

        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_workshops()

        elif choice == "2":
            register_participant()

        elif choice == "3":
            cancel_registration()

        elif choice == "4":
            view_registered()

        elif choice == "5":
            view_waiting_list()

        elif choice == "6":
            print("\nThank you for using Workshop Registration System!")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 6.")


if __name__ == "__main__":
    main()
