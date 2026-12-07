# registration.py - Registration Function (Member 3)
# This file handles participant registration for workshops

from data import workshops
from view import view_workshops


def register_participant():

    view_workshops()

    workshop_id = input("\nEnter Workshop ID: ").strip().upper()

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

    if participant_name.lower() in [
        name.lower() for name in workshop["registered"] + workshop["waiting_list"]
    ]:
        print("\nParticipant already exists in this workshop!")
        return

    available_seats = workshop["capacity"] - len(workshop["registered"])

    if available_seats > 0:

        workshop["registered"].append(participant_name)

        print("\nRegistration Successful!")
        print("Participant:", participant_name)
        print("Workshop:", workshop["name"])

    else:

        workshop["waiting_list"].append(participant_name)

        print("\nWorkshop is full!")
        print("Participant added to waiting list.")
        print("Waiting List Position:", len(workshop["waiting_list"]))
