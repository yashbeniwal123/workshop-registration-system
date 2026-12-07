# Phase 2: Object-Oriented Programming (OOP) Guide

This guide explains how your Phase 2 code works in simple terms, so all 4 team members can easily explain it to your teacher.

---

## 🏗️ Big Picture: 4 Classes Working Together

In Phase 1, we only had functions and dictionaries. In Phase 2, we organized the code into **4 simple classes** where each class has **one clear job**:

```mermaid
flowchart LR
    M["WorkshopMenu\n(main.py)\nShows menu & takes input"] -->|"has-a"| S["WorkshopSystem\n(system.py)\nManages all workshops"]
    S -->|"has-many"| W["Workshop\n(workshop.py)\nSeats, register & cancel"]
    W -->|"has-many"| P["Participant\n(participant.py)\nParticipant's name"]
    D["SAMPLE_WORKSHOPS\n(data.py)"] -.->|"loads initial data"| S
```

### ⭐ Key OOP Concept Used: **Composition ("Has-A" Relationship)**
- `WorkshopMenu` **has a** `WorkshopSystem` (`self.system`)
- `WorkshopSystem` **has** many `Workshop` objects (`self.workshops`)
- `Workshop` **has** many `Participant` objects (`self.registered` and `self.waiting_list`)

> [!TIP]
> If the teacher asks *"Where did you use composition?"*, you can point directly to these 3 relationships!

---

## 👥 4-Member Division for Teacher Explanation

### Member 1: `data.py` + `participant.py` (`Participant` class)
- **`data.py`**: Stores `SAMPLE_WORKSHOPS`, a simple list of dictionaries with sample workshop IDs, names, and seat capacities.
- **`Participant` class (`participant.py`)**:
  - `__init__(self, name)`: Stores the participant's name in `self.name`.
  - `matches(self, name)`: Compares names ignoring uppercase/lowercase (`self.name.lower() == name.lower()`).
  - `__str__(self)`: Returns `self.name` so `print(participant)` prints the person's name nicely.

---

### Member 2: `workshop.py` (`Workshop` class)
Represents **one** workshop and controls its own seat rules:
- **Attributes in `__init__`**:
  - `workshop_id`, `name`, `capacity`
  - `registered = []` (holds `Participant` objects)
  - `waiting_list = []` (holds `Participant` objects)
- **Methods**:
  - `available_seats()`: Calculates `self.capacity - len(self.registered)`.
  - `is_already_added(name)`: Loops through `registered + waiting_list` and uses `participant.matches(name)` to stop duplicates.
  - `register(participant)`: Adds to `registered` if seats are free; otherwise adds to `waiting_list`.
  - `cancel(name)`: Finds and removes the person from `registered`. If `waiting_list` is not empty, `pop(0)` moves the first waiting person into `registered`.

---

### Member 3: `system.py` (`WorkshopSystem` class)
Manages **all** workshops together:
- `__init__()`: Creates an empty `self.workshops = {}` dictionary and calls `load_sample_data()`.
- `load_sample_data()`: Loops over `SAMPLE_WORKSHOPS` from `data.py` and creates a `Workshop` object for each one.
- `validate_name(name)`: One shared helper that checks if the name is empty or contains non-letters (avoids repeating code).
- `get_all_workshops()` & `get_workshop(workshop_id)`: Easy ways to fetch workshops.
- `register_participant(workshop_id, name)` & `cancel_registration(workshop_id, name)`: Check the workshop ID and name first, then pass the work to the `Workshop` object.

---

### Member 4: `main.py` (`WorkshopMenu` class)
Handles **user interaction** (`input()` and `print()`):
- `__init__()`: Creates `self.system = WorkshopSystem()`.
- `display_menu()`: Prints options 1 to 6.
- `view_workshops()`, `view_registered()`, `view_waiting_list()`: Loop through `self.system.get_all_workshops()` and print the details.
- `register_participant()` & `cancel_registration()`: Take input from the user, call `self.system`, and print the returned message.
- `run()`: Runs the `while True` menu loop until option `6` is chosen.

---

## 🔄 Why This Design Helps in Phase 3 & Phase 4
Notice that `Participant`, `Workshop`, and `WorkshopSystem` do **not** use `input()` or `print()` — they just return `(True/False, message)`.
- In **Phase 3 (Error Handling)**, we can easily add stronger checks in `WorkshopSystem` and `Workshop`.
- In **Phase 4 (Flask)**, web forms can call `system.register_participant(...)` and `system.cancel_registration(...)` directly and show the returned `message` on the web page!
