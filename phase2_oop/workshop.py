# workshop.py - Workshop Class
# Represents one workshop with seats, registered list, and waiting list


class Workshop:
    """Manages seats, registrations, and waiting list for a single workshop."""

    def __init__(self, workshop_id, name, capacity):
        self.workshop_id = workshop_id
        self.name = name
        self.capacity = capacity
        self.registered = []      # List of Participant objects (Composition)
        self.waiting_list = []    # List of Participant objects (Composition)

    def available_seats(self):
        """Return the number of open seats remaining."""
        return self.capacity - len(self.registered)

    def is_already_added(self, name):
        """Check if a participant is already registered or on the waiting list."""
        for participant in self.registered + self.waiting_list:
            if participant.matches(name):
                return True
        return False

    def register(self, participant):
        """Register a participant, or add them to the waiting list if full."""
        if self.is_already_added(participant.name):
            return False, "Participant already exists in this workshop!"

        if self.available_seats() > 0:
            self.registered.append(participant)
            return True, (
                f"Registration Successful!\n"
                f"Participant: {participant.name}\n"
                f"Workshop: {self.name}"
            )

        self.waiting_list.append(participant)
        position = len(self.waiting_list)
        return True, (
            f"Workshop is full!\n"
            f"Participant added to waiting list.\n"
            f"Waiting List Position: {position}"
        )

    def cancel(self, name):
        """Cancel a registration and promote the next waiting participant."""
        target = None
        for participant in self.registered:
            if participant.matches(name):
                target = participant
                break

        if target is None:
            return False, "Participant registration not found!"

        self.registered.remove(target)
        message = "Registration cancelled successfully!"

        if len(self.waiting_list) > 0:
            next_person = self.waiting_list.pop(0)
            self.registered.append(next_person)
            message += (
                f"\nA seat has been automatically allocated!\n"
                f"New Participant: {next_person.name}"
            )
        else:
            message += "\nThe seat is now available for new registrations."

        return True, message
