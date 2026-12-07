# Workshop Registration System

A mini project where participants register for workshops with limited seats. When a booking is cancelled, the next person on the waiting list is automatically offered the place.

---

## Project Phases

| Phase | Folder | Focus | Status |
|---|---|---|---|
| **Phase 1** | `phase1_procedural/` | Procedural programming (functions, loops, conditionals, dictionaries/lists) | ✅ Completed |
| **Phase 2** | `phase2_oop/` | Object-Oriented Programming (classes, composition, separation of UI & logic) | ✅ Completed |
| **Phase 3** | `phase3_error_handling/` | Error handling & testing (normal, boundary, and failure cases) | ⏳ Upcoming |
| **Phase 4** | `phase4_flask/` | Flask web front end (routes, HTML templates, forms) | ⏳ Upcoming |

---

## Folder Structure

```text
python project/
├── README.md                  <- Project overview and phase tracker
├── guide.txt                  <- Original assignment description
├── .gitignore                 <- Files excluded from GitHub (e.g. __pycache__/)
│
├── phase1_procedural/         <- Phase 1: Procedural Python
│   ├── data.py
│   ├── view.py
│   ├── registration.py
│   ├── cancellation.py
│   └── main.py
│
├── phase2_oop/                <- Phase 2: Object-Oriented Python
│   ├── data.py
│   ├── participant.py
│   ├── workshop.py
│   ├── system.py
│   ├── main.py
│   └── EXPLANATION.md         <- Simple explanation of why & how OOP concepts are used
│
├── phase3_error_handling/     <- Phase 3: Validation, Exceptions & Tests (Upcoming)
│   └── README.md
│
└── phase4_flask/              <- Phase 4: Flask Web Application (Upcoming)
    └── README.md
```

---

## How to Run

### Run Phase 1 (Procedural)
```powershell
python phase1_procedural/main.py
```

### Run Phase 2 (Object-Oriented)
```powershell
python phase2_oop/main.py
```

---

## Team Division (Phase 2)

| Member | File | Responsibility |
|---|---|---|
| **Member 1** | `phase2_oop/data.py` & `phase2_oop/participant.py` | Sample workshop data and `Participant` class |
| **Member 2** | `phase2_oop/workshop.py` | `Workshop` class (seats, register, cancel, waiting-list promotion) |
| **Member 3** | `phase2_oop/system.py` | `WorkshopSystem` class (manages all workshops and validation) |
| **Member 4** | `phase2_oop/main.py` | `WorkshopMenu` class (console menu and user interaction) |
