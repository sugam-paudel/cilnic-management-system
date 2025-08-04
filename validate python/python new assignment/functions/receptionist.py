# main.py
import os;
from .validate import validate_name, validate_email, validate_contact, validate_gender, validate_passport_number, validate_dob, validate_age, validate_input

def receptionist_menu():
    """Display the receptionist menu and handle user choices."""
    while True:
        print("\nReceptionist Menu")
        print("1. Register New Patient")
        print("2. Edit Patient Information")
        print("3. View Patient Information")
        print("4. Delete Patient")
        print("5. Manage Patient Queue")
        print("6. Logout")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            register_patient()
        elif choice == '2':
            edit_patient()
        elif choice == '3':
            view_patient()
        elif choice == '4':
            delete_patient()
        elif choice == '5':
            patient_queue_menu()
        elif choice == '6':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")

def register_patient():
    """Register a new patient."""
    id_number = validate_passport_number("ID/Passport Number: ")
    name = validate_name("Name: ")
    address = input("Address: ").strip()
    dob = validate_dob("Birth Date (YYYY-MM-DD): ")
    age = validate_age("Age: ")
    contact = validate_contact("Contact Number: ")
    nationality = validate_name("Nationality: ")
    gender = validate_gender("Gender (M/F): ")
    
    # Save patient information to file
    append_to_file('patients.txt', f"{id_number},{name},{address},{dob},{age},{contact},{nationality},{gender}")
    print("Patient registered successfully!")

def edit_patient():
    """Edit an existing patient's information."""
    id_number = input("Enter ID/Passport Number of the patient to edit: ").strip()
    patients = read_file('patients.txt')
    for i, patient in enumerate(patients):
        if patient.startswith(id_number):
            print("Editing patient:", patient.strip())
            name = validate_name("Name: ")
            address = input("Address: ").strip()
            dob = validate_dob("Birth Date (YYYY-MM-DD): ")
            age = validate_age("Age: ")
            contact = validate_contact("Contact Number: ")
            nationality = validate_name("Nationality: ")
            gender = validate_gender("Gender (M/F): ")
            
            # Update patient information
            patients[i] = f"{id_number},{name},{address},{dob},{age},{contact},{nationality},{gender}\n"
            write_file('patients.txt', patients)
            print("Patient information updated successfully!")
            return
    print("Patient not found.")

def view_patient():
    """View a patient's information."""
    id_number = input("Enter ID/Passport Number of the patient to view: ").strip()
    patients = read_file('patients.txt')
    for patient in patients:
        if patient.startswith(id_number):
            print("Patient information:", patient.strip())
            return
    print("Patient not found.")

def delete_patient():
    """Delete a patient's record."""
    id_number = input("Enter ID/Passport Number of the patient to delete: ").strip()
    patients = read_file('patients.txt')
    for i, patient in enumerate(patients):
        if patient.startswith(id_number):
            del patients[i]
            write_file('patients.txt', patients)
            print("Patient deleted successfully!")
            return
    print("Patient not found.")

def patient_queue_menu():
    """Display the patient queue menu and handle user choices."""
    while True:
        print("\nPatient Queue Menu")
        print("1. Add Patient to Queue")
        print("2. View Queue")
        print("3. Update Patient Status in Queue")
        print("0. Back to Receptionist Menu")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            add_patient_to_queue()
        elif choice == '2':
            view_queue()
        elif choice == '3':
            update_patient_status()
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")

def add_patient_to_queue():
    """Add a patient to the queue."""
    id_number = input("Enter ID/Passport Number of the patient to add to queue: ").strip()
    patients = read_file('patients.txt')
    for patient in patients:
        if patient.startswith(id_number):
            append_to_file('queue.txt', f"{id_number},waiting")
            print("Patient added to queue successfully!")
            return
    print("Patient not found.")

def view_queue():
    """View the current queue."""
    queue = read_file('queue.txt')
    if not queue:
        print("The queue is empty.")
    else:
        for entry in queue:
            id_number, status = entry.strip().split(',')
            print(f"ID: {id_number}, Status: {status}")

def update_patient_status():
    """Update a patient's status in the queue."""
    id_number = input("Enter ID/Passport Number of the patient to update status: ").strip()
    new_status = input("Enter new status (waiting, dispensary, cashier, complete): ").strip().lower()
    
    # Validate status
    if new_status not in ['waiting', 'dispensary', 'cashier', 'complete']:
        print("Invalid status. Please enter one of: waiting, dispensary, cashier, complete.")
        return
    
    queue = read_file('queue.txt')
    for i, entry in enumerate(queue):
        if entry.startswith(id_number):
            queue[i] = f"{id_number},{new_status}\n"
            write_file('queue.txt', queue)
            print("Patient status updated successfully!")
            return
    print("Patient not found in queue.")

# Placeholder functions for file operations
def read_file(filename):
    """Read the contents of a file and return a list of lines."""
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            return file.readlines()
    else:
        return []

def append_to_file(filename, content):
    """Append content to a file."""
    with open(filename, 'a') as file:
        file.write(content + '\n')

def write_file(filename, content):
    """Write content to a file, overwriting existing contents."""
    with open(filename, 'w') as file:
        file.writelines(content)
