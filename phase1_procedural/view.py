# view.py - View Functions (Member 2)
# This file handles displaying workshops and registered participants

from data import workshops


def view_workshops():

    print("\n========== AVAILABLE WORKSHOPS ==========")

    for workshop_id, details in workshops.items():

        available_seats = details["capacity"] - len(details["registered"])

        print("\nWorkshop ID:", workshop_id)
        print("Workshop Name:", details["name"])
        print("Total Seats:", details["capacity"])
        print("Available Seats:", available_seats)
        print("----------------------------------------")


def view_registered():

    print("\n========== REGISTERED PARTICIPANTS ==========")

    for workshop_id, details in workshops.items():

        print("\nWorkshop ID:", workshop_id)
        print("Workshop Name:", details["name"])

        if len(details["registered"]) > 0:

            print("Registered Participants:")

            for participant in details["registered"]:
                print("-", participant)

        else:

            print("No participants registered.")

        print("Total Registered:", len(details["registered"]))

        available_seats = details["capacity"] - len(details["registered"])

        print("Available Seats:", available_seats)
        print("----------------------------------------")
