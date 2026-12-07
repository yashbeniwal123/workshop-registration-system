# system.py - WorkshopSystem Class
# Manages all workshops and coordinates registration and cancellation

from data import SAMPLE_WORKSHOPS
from participant import Participant
from workshop import Workshop


class WorkshopSystem:
    """Coordinates all workshops, validation, registration, and cancellation."""

    def __init__(self):
        self.workshops = {}  # Dictionary of Workshop objects (Composition)
        self.load_sample_data()

    def load_sample_data(self):
        """Create Workshop objects from the sample data."""
        for item in SAMPLE_WORKSHOPS:
            workshop = Workshop(item["id"], item["name"], item["capacity"])
            self.workshops[item["id"]] = workshop

    def validate_name(self, name):
        """Check that a participant name is non-empty and alphabetic."""
        if name == "":
            return False, "Participant name cannot be empty!"
        if not name.replace(" ", "").isalpha():
            return False, "Invalid name! Please enter alphabets only."
        return True, ""

    def get_all_workshops(self):
        """Return a list of all Workshop objects."""
        return list(self.workshops.values())

    def get_workshop(self, workshop_id):
        """Return a Workshop object by ID, or None if not found."""
        return self.workshops.get(workshop_id)

    def register_participant(self, workshop_id, participant_name):
        """Validate inputs and register a participant in the chosen workshop."""
        workshop = self.get_workshop(workshop_id)
        if workshop is None:
            return False, "Invalid Workshop ID!"

        is_valid, error_message = self.validate_name(participant_name)
        if not is_valid:
            return False, error_message

        participant = Participant(participant_name)
        return workshop.register(participant)

    def cancel_registration(self, workshop_id, participant_name):
        """Validate inputs and cancel a participant's registration."""
        workshop = self.get_workshop(workshop_id)
        if workshop is None:
            return False, "Invalid Workshop ID!"

        is_valid, error_message = self.validate_name(participant_name)
        if not is_valid:
            return False, error_message

        return workshop.cancel(participant_name)
