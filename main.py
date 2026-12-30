"""Hospital Emergency Patient Queue - menu program.

Run with:  python main.py
"""

from patient_heap import Patient, PatientHeap

LEVELS = {
    1: "Critical",
    2: "Very urgent",
    3: "Urgent",
    4: "Less urgent",
    5: "Not urgent",
}

MENU = """
===== HOSPITAL EMERGENCY QUEUE =====
1. Register new patient
2. Call next patient
3. View next patient
4. Search patient by ID
5. Update urgency level
6. Remove patient
7. Show waiting list
8. Exit"""


def read_number(message, low, high):
    """Keep asking until the user enters a whole number in the range."""
    while True:
        text = input(message).strip()
        try:
            number = int(text)
        except ValueError:
            print("  Error: please enter a whole number.")
            continue
        if low <= number <= high:
            return number
        print(f"  Error: enter a number from {low} to {high}.")


def read_text(message):
    """Keep asking until the user enters something."""
    while True:
        text = input(message).strip()
        if text:
            return text
        print("  Error: this field cannot be empty.")


def show(patient):
    """Print one patient on one line."""
    print(f"  ID {patient.patient_id} | {patient.name} | Age {patient.age} | "
          f"{patient.problem} | Level {patient.level} "
          f"({LEVELS[patient.level]})")


def show_list(queue):
    """Print all waiting patients in the order they will be treated."""
    if len(queue) == 0:
        print("  No patients are waiting.")
        return
    print(f"  {'No.':<5}{'ID':<6}{'Name':<16}{'Age':<5}"
          f"{'Problem':<18}{'Level'}")
    for number, p in enumerate(queue.in_order(), start=1):
        print(f"  {number:<5}{p.patient_id:<6}{p.name:<16}{p.age:<5}"
              f"{p.problem:<18}{p.level} - {LEVELS[p.level]}")


def main():
    queue = PatientHeap()
    next_number = 1    # used for both the arrival order and the patient ID

    while True:
        print(MENU)
        choice = read_number("Enter choice: ", 1, 8)

        if choice == 1:
            name = read_text("  Name: ")
            age = read_number("  Age: ", 0, 120)
            problem = read_text("  Problem: ")
            level = read_number("  Urgency level (1-5): ", 1, 5)
            patient = Patient(100 + next_number, name, age, problem,
                              level, next_number)
            queue.insert(patient)
            next_number += 1
            print("  Patient registered:")
            show(patient)

        elif choice == 2:
            patient = queue.extract_min()
            if patient is None:
                print("  No patients are waiting.")
            else:
                print("  Please send this patient to the doctor:")
                show(patient)
                print(f"  Patients still waiting: {len(queue)}")

        elif choice == 3:
            patient = queue.peek()
            if patient is None:
                print("  No patients are waiting.")
            else:
                print("  Next patient will be:")
                show(patient)

        elif choice == 4:
            patient = queue.search(read_number("  Patient ID: ", 1, 999999))
            if patient is None:
                print("  Patient not found.")
            else:
                show(patient)

        elif choice == 5:
            patient_id = read_number("  Patient ID: ", 1, 999999)
            if queue.search(patient_id) is None:
                print("  Patient not found.")
            else:
                level = read_number("  New urgency level (1-5): ", 1, 5)
                queue.update_level(patient_id, level)
                print("  Level updated:")
                show(queue.search(patient_id))

        elif choice == 6:
            patient = queue.remove(read_number("  Patient ID: ", 1, 999999))
            if patient is None:
                print("  Patient not found.")
            else:
                print("  Patient removed:")
                show(patient)

        elif choice == 7:
            show_list(queue)

        else:
            print("  Program closed.")
            break


if __name__ == "__main__":
    main()