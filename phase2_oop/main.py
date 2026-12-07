# main.py - Menu Interface (WorkshopMenu Class)
# Handles user interaction and connects the menu to WorkshopSystem

from system import WorkshopSystem


class WorkshopMenu:
    """Menu-driven console interface for the Workshop Registration System."""

    def __init__(self):
        self.system = WorkshopSystem()  # Composition: Menu has a WorkshopSystem

    def display_menu(self):
        """Print the main menu options."""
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

    def view_workshops(self):
        """Display all workshops and their available seats."""
        print("\n========== AVAILABLE WORKSHOPS ==========")

        for workshop in self.system.get_all_workshops():
            print("\nWorkshop ID:", workshop.workshop_id)
            print("Workshop Name:", workshop.name)
            print("Total Seats:", workshop.capacity)
            print("Available Seats:", workshop.available_seats())
            print("----------------------------------------")

    def register_participant(self):
        """Prompt for workshop ID and name, then register the participant."""
        self.view_workshops()

        workshop_id = input("\nEnter Workshop ID: ").strip().upper()
        if self.system.get_workshop(workshop_id) is None:
            print("\nInvalid Workshop ID!")
            return

        participant_name = input("Enter Participant Name: ").strip()

        _, message = self.system.register_participant(
            workshop_id, participant_name
        )
        print("\n" + message)

    def cancel_registration(self):
        """Prompt for workshop ID and name, then cancel the registration."""
        print("\n========== CANCEL REGISTRATION ==========")

        workshop_id = input("Enter Workshop ID: ").strip().upper()
        if self.system.get_workshop(workshop_id) is None:
            print("\nInvalid Workshop ID!")
            return

        participant_name = input("Enter Participant Name: ").strip()

        _, message = self.system.cancel_registration(
            workshop_id, participant_name
        )
        print("\n" + message)

    def view_registered(self):
        """Display registered participants for each workshop."""
        print("\n========== REGISTERED PARTICIPANTS ==========")

        for workshop in self.system.get_all_workshops():
            print("\nWorkshop ID:", workshop.workshop_id)
            print("Workshop Name:", workshop.name)

            if len(workshop.registered) > 0:
                print("Registered Participants:")
                for participant in workshop.registered:
                    print("-", participant)
            else:
                print("No participants registered.")

            print("Total Registered:", len(workshop.registered))
            print("Available Seats:", workshop.available_seats())
            print("----------------------------------------")

    def view_waiting_list(self):
        """Display waiting list participants for each workshop."""
        print("\n========== WORKSHOP WAITING LIST ==========")

        for workshop in self.system.get_all_workshops():
            print("\nWorkshop ID:", workshop.workshop_id)
            print("Workshop Name:", workshop.name)

            if len(workshop.waiting_list) > 0:
                print("Waiting List Participants:")
                for position, participant in enumerate(
                    workshop.waiting_list, start=1
                ):
                    print(position, ".", participant)
            else:
                print("No participants in waiting list.")

            print("Total Waiting:", len(workshop.waiting_list))
            print("----------------------------------------")

    def run(self):
        """Run the main menu loop until the user exits."""
        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.view_workshops()
            elif choice == "2":
                self.register_participant()
            elif choice == "3":
                self.cancel_registration()
            elif choice == "4":
                self.view_registered()
            elif choice == "5":
                self.view_waiting_list()
            elif choice == "6":
                print("\nThank you for using Workshop Registration System!")
                break
            else:
                print("\nInvalid choice! Please select between 1 and 6.")


if __name__ == "__main__":
    app = WorkshopMenu()
    app.run()
