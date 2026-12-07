# cancellation.py - Cancellation & Waiting List Functions (Member 4)
# This file handles cancelling registration and viewing waiting lists

from data import workshops


def cancel_registration():

    print("\n========== CANCEL REGISTRATION ==========")

    workshop_id = input("Enter Workshop ID: ").strip().upper()

    if workshop_id not in workshops:
        print("\nInvalid Workshop ID!")
        return

    participant_name = input("Enter Participant Name: ").strip()

    if participant_name == "":
        print("\nParticipant name cannot be empty!")
        return

    if not participant_name.replace(" ", "").isalpha():
        print("\nInvalid name! Please enter alphabets only.")
        return

    workshop = workshops[workshop_id]

    registered_names = {
        name.lower(): name for name in workshop["registered"]
    }

    if participant_name.lower() not in registered_names:
        print("\nParticipant registration not found!")
        return

    actual_name = registered_names[participant_name.lower()]
    workshop["registered"].remove(actual_name)

    print("\nRegistration cancelled successfully!")

    if len(workshop["waiting_list"]) > 0:

        next_participant = workshop["waiting_list"].pop(0)

        workshop["registered"].append(next_participant)

        print("\nA seat has been automatically allocated!")
        print("New Participant:", next_participant)

    else:

        print("\nThe seat is now available for new registrations.")


def view_waiting_list():

    print("\n========== WORKSHOP WAITING LIST ==========")

    for workshop_id, details in workshops.items():

        print("\nWorkshop ID:", workshop_id)
        print("Workshop Name:", details["name"])

        if len(details["waiting_list"]) > 0:

            print("Waiting List Participants:")

            for position, participant in enumerate(
                details["waiting_list"], start=1
            ):
                print(position, ".", participant)

        else:

            print("No participants in waiting list.")

        print("Total Waiting:", len(details["waiting_list"]))
        print("----------------------------------------")
