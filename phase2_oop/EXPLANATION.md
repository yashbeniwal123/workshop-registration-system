# Workshop Registration System — Complete Explanation (Phase 2: OOP)

This document explains **why** each Python and Object-Oriented Programming (OOP) concept was used in our project and **how** it works in simple words, so any team member can easily explain it to the teacher.

---

## 1. Why Did We Move From Phase 1 to Phase 2?

In **Phase 1 (Procedural Programming)**, we had global dictionaries and functions. Everything accessed and modified the raw `workshops` dictionary directly.

In **Phase 2 (Object-Oriented Programming)**, we converted the program into **classes** so that:
1. **Real-world items become objects**: A `Participant` and a `Workshop` are represented just like real-world things.
2. **Each file has one clear job**: Logic, data, and user menus are separated cleanly.
3. **Easier to maintain and upgrade**: In Phase 3 (Error Handling) and Phase 4 (Flask Web App), we can reuse the exact same `WorkshopSystem`, `Workshop`, and `Participant` classes without rewriting the business logic.

---

## 2. Project Files & Their Responsibilities

| File | Class / Data | Responsibility |
|---|---|---|
| `data.py` | `SAMPLE_WORKSHOPS` | Holds the starting workshop records (ID, name, capacity). |
| `participant.py` | `Participant` | Represents one participant and their name. |
| `workshop.py` | `Workshop` | Represents one workshop: tracks seats, registered list, waiting list, registration, and cancellation. |
| `system.py` | `WorkshopSystem` | Manages all `Workshop` objects together, validates names, and coordinates actions. |
| `main.py` | `WorkshopMenu` | Handles the console menu (`print` and `input`) and talks to `WorkshopSystem`. |

---

## 3. OOP & Python Concepts Used (Why and How)

### A. Classes and Objects (`class`, `__init__`, `self`)
- **Why we used it:** Instead of storing workshop details in loose dictionaries, a `class` acts as a blueprint that groups **data (attributes)** and **actions (methods)** together in one place.
- **How it works in our code:**
  - In `participant.py`, `class Participant` is the blueprint for a person. When we write `Participant("Alice")`, Python creates an object where `self.name` is `"Alice"`.
  - In `workshop.py`, `class Workshop` is the blueprint for a workshop. Each `Workshop` object keeps its own `workshop_id`, `name`, `capacity`, `registered`, and `waiting_list`.
  - `__init__` is the **constructor** — it runs automatically when an object is created to set its starting values.
  - `self` refers to the **current object** (for example, `W101`'s `self.registered` is separate from `W102`'s `self.registered`).

---

### B. Composition ("Has-A" Relationship)
- **Why we used it:** `guide.txt` asks us to *"Use composition or inheritance where it fits your design."* We chose **Composition** because our objects naturally contain other objects ("has-a" relationship), whereas inheritance ("is-a" relationship) would feel forced here.
- **How it works in our code:**
  1. `WorkshopMenu` **has a** `WorkshopSystem`:
     ```python
     self.system = WorkshopSystem()   # in main.py
     ```
  2. `WorkshopSystem` **has many** `Workshop` objects inside a dictionary:
     ```python
     self.workshops = {}              # in system.py, filled with Workshop objects
     ```
  3. `Workshop` **has many** `Participant` objects inside two lists:
     ```python
     self.registered = []             # in workshop.py, holds Participant objects
     self.waiting_list = []           # in workshop.py, holds Participant objects
     ```

---

### C. Clear Separation of Responsibilities (Logic vs. User Interface)
- **Why we used it:** If `Workshop` used `input()` and `print()` directly, we could not reuse it in Phase 4 (when we build a Flask website instead of a terminal menu). Separating logic from `input()`/`print()` keeps the code clean and reusable.
- **How it works in our code:**
  - `Participant`, `Workshop`, and `WorkshopSystem` **never** call `input()` or `print()`. They only process data and return results.
  - `WorkshopMenu` (in `main.py`) is the **only** class that asks the user for `input()` and prints output to the screen.

---

### D. Returning `(success, message)` Tuples
- **Why we used it:** When registering or cancelling, `WorkshopMenu` needs to know what message to display to the user (and later, Flask will need to know whether an action succeeded or failed so it can show success/error messages on the webpage).
- **How it works in our code:**
  - `register()` and `cancel()` return two values: a boolean (`True` or `False`) and a message string.
  - Example:
    ```python
    return False, "Participant registration not found!"
    ```
  - In `main.py`, we unpack it simply:
    ```python
    _, message = self.system.register_participant(workshop_id, participant_name)
    print("\n" + message)
    ```
    *(The `_` just means "we don't need the True/False value in the console right now, only the message".)*

---

### E. Special (Dunder) Methods: `__str__` and `__name__ == "__main__"`
1. **`__str__(self)` in `participant.py`:**
   - **Why:** If you try to `print(participant)` without `__str__`, Python prints something ugly like `<participant.Participant object at 0x000001...>`.
   - **How:** Defining `def __str__(self): return self.name` tells Python to print the person's actual name when `print(participant)` is called in `view_registered()` or `view_waiting_list()`.
2. **`if __name__ == "__main__":` in `main.py`:**
   - **Why:** Prevents the menu loop from starting automatically if `main.py` is ever imported by another file.
   - **How:** When you run `python main.py` directly, Python sets `__name__` to `"__main__"`, so `app = WorkshopMenu()` and `app.run()` execute.

---

### F. Data Structures Used (`dict` and `list`)
1. **Dictionary (`self.workshops` in `system.py`):**
   - **Why:** Gives fast lookup by Workshop ID (e.g., `"W101"`). Using `.get(workshop_id)` safely returns `None` if an invalid ID is entered instead of crashing.
2. **Lists (`self.registered` and `self.waiting_list` in `workshop.py`):**
   - **Why:** Lists preserve the **order** in which participants arrive, which is essential for a waiting list!
   - **How (FIFO — First In, First Out):**
     - New waiting participants are added to the **end** using `.append(participant)`.
     - When someone cancels, the **first** person waiting (index `0`) is removed and promoted using `.pop(0)` and `.append(next_person)`.

---

### G. Input Cleaning & Shared Validation (`validate_name`)
- **Why we used it:** In Phase 1, the empty-name check and letters-only check were copy-pasted in both registration and cancellation. Putting them into one method `validate_name()` in `WorkshopSystem` avoids duplicate code.
- **How it works:**
  - `.strip()` removes accidental spaces before/after input.
  - `.upper()` converts `"w101"` to `"W101"` so lowercase workshop IDs still work.
  - `name.replace(" ", "").isalpha()` removes spaces between first and last names, then checks that all remaining characters are letters (so `"Alice Smith"` is allowed, while `"Alice123"` is rejected).

---

### H. Case-Insensitive Name Matching (`matches` method)
- **Why we used it:** If someone registered as `"Alice"` and later types `"alice"` to cancel (or tries to register again as `"ALICE"`), the system should still recognize it as the same person.
- **How it works:**
  - In `Participant`, `self.name.lower() == name.lower()` converts both names to lowercase before comparing, while still keeping the original capitalization (`"Alice"`) stored in `self.name`.

---

### I. Loops and Built-in Helpers
- **`while True:` in `WorkshopMenu.run()`:** Keeps showing the menu repeatedly until the user picks option `6` (`break`).
- **`for` loops:** Used to check all workshops (`get_all_workshops()`), print participants, and search for matching names.
- **`enumerate(workshop.waiting_list, start=1)`:** Automatically gives each waiting participant a position number (`1`, `2`, `3`, ...) when printing the waiting list.

---

## 4. Step-by-Step Flow (How Everything Connects)

### Example 1: Registering for a Full Workshop
1. User selects `2` in `WorkshopMenu.run()`.
2. `WorkshopMenu.register_participant()` asks for Workshop ID (`W102`) and Name (`Charlie`).
3. It calls `self.system.register_participant("W102", "Charlie")`.
4. `WorkshopSystem` finds the `W102` `Workshop` object, calls `validate_name("Charlie")`, creates `Participant("Charlie")`, and calls `workshop.register(participant)`.
5. `Workshop.register()` checks `is_already_added("Charlie")` -> `False`.
6. `Workshop.available_seats()` is `0`, so it runs `self.waiting_list.append(participant)` and returns `(True, "Workshop is full! ...")`.
7. `WorkshopMenu` prints that message.

### Example 2: Cancelling a Registration (Auto-Promotion)
1. User selects `3` and enters `W102` and `alice`.
2. `WorkshopSystem.cancel_registration()` validates the workshop and name, then calls `workshop.cancel("alice")`.
3. `Workshop.cancel()` loops through `self.registered`, finds `Alice` using `participant.matches("alice")`, and removes her with `self.registered.remove(target)`.
4. Because `len(self.waiting_list) > 0`, it runs `next_person = self.waiting_list.pop(0)` (gets `Charlie`) and `self.registered.append(next_person)`.
5. `Workshop` returns the confirmation message showing `Charlie` was automatically allocated the seat, and `WorkshopMenu` prints it.

---

## 5. Quick Q&A for Teacher Viva

1. **Q: Where did you use Object-Oriented Programming?**
   - **A:** We created 4 classes with clear responsibilities: `Participant`, `Workshop`, `WorkshopSystem`, and `WorkshopMenu`.
2. **Q: Did you use composition or inheritance? Why?**
   - **A:** We used **composition** ("has-a" relationship): `WorkshopMenu` has a `WorkshopSystem`, `WorkshopSystem` has `Workshop` objects, and `Workshop` has `Participant` objects. It fits naturally because a workshop contains participants rather than inheriting from them.
3. **Q: How does the waiting list work?**
   - **A:** It works like a queue (First-In, First-Out) using a Python list. New people go to the back with `.append()`, and on cancellation `.pop(0)` promotes the first person waiting into `registered`.
4. **Q: Why didn't you put `print()` and `input()` inside `Workshop` or `WorkshopSystem`?**
   - **A:** To separate logic from the user interface. That way the same classes can be connected directly to Flask web pages in Phase 4.
5. **Q: How do you prevent duplicate registrations?**
   - **A:** `Workshop.is_already_added()` checks both `registered` and `waiting_list` using `participant.matches()`, which compares names in lowercase.
