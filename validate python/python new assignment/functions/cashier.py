# cashier_menu.py
import os;
from .validate import validate_id_number, validate_amount

def cashier_menu():
    while True:
        print("\nCashier Menu")
        print("1. Search Patients by ID/Passport Number")
        print("2. Generate Payment Receipt")
        print("3. View Payment Receipt")
        print("4. Logout")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            search_patient()
        elif choice == '2':
            generate_payment_receipt()
        elif choice == '3':
            view_payment_receipt()
        elif choice == '4':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")

def search_patient():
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

def generate_payment_receipt():
    id_number = validate_id_number("Enter ID/Passport Number of the patient: ")
    amount = validate_amount("Enter amount to be paid: ")
    append_to_file('receipts.txt', f"{id_number},{amount}")
    print("Payment receipt generated successfully!")

def view_payment_receipt():
    id_number = validate_id_number("Enter ID/Passport Number of the patient to view receipt: ")
    receipts = read_file('receipts.txt')
    found = False
    for receipt in receipts:
        if receipt.startswith(id_number):
            print("Receipt:", receipt.strip())
            found = True
            break
    if not found:
        print("No receipt found for this patient.")
def cashier_login():
    global logged_in, login_attempts, users
    while login_attempts < 3 and not logged_in:
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username in users and users[username] == password:
            logged_in = True
            print("Login successful!")
        else:
            login_attempts += 1
            print("Incorrect username or password. Please try again.")
    
    if not logged_in:
        print("Maximum login attempts exceeded. Returning to previous menu.")


# Placeholder functions for file operations
def read_file(filename):
    """Read the contents of a file and return a list of lines."""
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            return file.readlines()
    else:
        return []

def append_to_file(filename, content):
    with open(filename, 'a') as file:
        file.write(content + '\n')
