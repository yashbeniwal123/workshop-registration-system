# participant.py - Participant Class
# Represents a single person who registers for a workshop


class Participant:
    """Stores a participant's name and supports case-insensitive comparison."""

    def __init__(self, name):
        self.name = name

    def matches(self, name):
        """Return True if this participant's name matches the given name."""
        return self.name.lower() == name.lower()

    def __str__(self):
        return self.name
