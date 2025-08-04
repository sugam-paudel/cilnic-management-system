# doctor_menu.py
import os;
from .validate import validate_id_number, validate_medical_result, validate_certification_details

def doctor_menu():
    """Display the doctor menu and handle user choices."""
    while True:
        print("\nDoctor Menu")
        print("1. Search Patient by ID/Passport Number")
        print("2. View Patients Visit and Medication History")
        print("3. Add New Medical Result")
        print("4. Add/View Medical Certification (MC)")
        print("5. Logout")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            search_patient()
        elif choice == '2':
            view_medical_history()
        elif choice == '3':
            add_medical_result()
        elif choice == '4':
            manage_medical_certification()
        elif choice == '5':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")

def search_patient():
    """Search for a patient by ID/Passport Number and display information if found."""
    id_number = validate_id_number("Enter ID/Passport Number of the patient to search: ")
    patients = read_file('patients.txt')
    found = False
    for patient in patients:
        if patient.startswith(id_number):
            print("Patient information:", patient.strip())
            found = True
            break
    if not found:
        print("Patient not found.")

def view_medical_history():
    """View a patient's visit and medication history."""
    id_number = validate_id_number("Enter ID/Passport Number of the patient to view history: ")
    history = read_file('receipts.txt')
    found = False
    for entry in history:
        if entry.startswith(id_number):
            print("History:", entry.strip())
            found = True
    if not found:
        print("No history found for this patient.")

def add_medical_result():
    """Add a new medical result for a patient."""
    id_number = validate_id_number("Enter ID/Passport Number of the patient to add medical result: ")
    result = validate_medical_result("Enter medical result: ")
    append_to_file('medical_results.txt', f"{id_number},{result}")
    print("Medical result added successfully!")

def manage_medical_certification():
    """Add or view medical certification for a patient."""
    id_number = validate_id_number("Enter ID/Passport Number of the patient: ")
    certification = validate_certification_details("Enter medical certification details: ")
    append_to_file('medical_certificates.txt', f"{id_number},{certification}")
    print("Medical certification added successfully!")
    view_medical_certifications(id_number)

def view_medical_certifications(id_number):
    """View medical certifications for a patient."""
    certifications = read_file('medical_certificates.txt')
    found = False
    for entry in certifications:
        if entry.startswith(id_number):
            print("Certification:", entry.strip())
            found = True
    if not found:
        print("No certifications found for this patient.")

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
