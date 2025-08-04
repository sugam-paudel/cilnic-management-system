# pharmacist.py
import os;
from .validate import validate_input, validate_drug_name

def pharmacist_menu():
    """Display the pharmacist menu and handle user choices."""
    while True:
        print("\nPharmacist Menu")
        print("1. Search Drugs")
        print("2. View All Drugs")
        print("3. Add New Drugs")
        print("4. Edit Drug Information")
        print("5. Delete Drugs")
        print("6. Logout")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            search_drugs()
        elif choice == '2':
            view_all_drugs()
        elif choice == '3':
            add_drugs()
        elif choice == '4':
            edit_drug_information()
        elif choice == '5':
            delete_drugs()
        elif choice == '6':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")

def search_drugs():
    """Search for drugs by name."""
    drug_name = validate_drug_name("Enter drug name to search: ")
    drugs = read_file('drugs.txt')
    found = False
    for drug in drugs:
        if drug_name.lower() in drug.lower():
            print("Drug found:", drug.strip())
            found = True
    if not found:
        print("Drug not found.")

def view_all_drugs():
    """View all drugs in the inventory."""
    drugs = read_file('drugs.txt')
    if not drugs:
        print("No drugs available.")
    else:
        for drug in drugs:
            print(drug.strip())

def add_drugs():
    """Add a new drug to the inventory."""
    drug_name = validate_drug_name("Enter drug name: ")
    quantity = validate_input("Enter quantity: ", r"^\d+$", "Quantity should be a number.")
    price = validate_input("Enter price: ", r"^\d+(\.\d{2})?$", "Price should be a valid amount.")
    append_to_file('drugs.txt', f"{drug_name},{quantity},{price}")
    print("Drug added successfully!")

def edit_drug_information():
    """Edit information of an existing drug."""
    drug_name = validate_drug_name("Enter the name of the drug to edit: ")
    drugs = read_file('drugs.txt')
    found = False
    for i, drug in enumerate(drugs):
        if drug.startswith(drug_name):
            print("Editing drug:", drug.strip())
            quantity = validate_input("Enter new quantity: ", r"^\d+$", "Quantity should be a number.")
            price = validate_input("Enter new price: ", r"^\d+(\.\d{2})?$", "Price should be a valid amount.")
            drugs[i] = f"{drug_name},{quantity},{price}\n"
            write_file('drugs.txt', drugs)
            print("Drug information updated successfully!")
            found = True
            break
    if not found:
        print("Drug not found.")

def delete_drugs():
    """Delete a drug from the inventory."""
    drug_name = validate_drug_name("Enter the name of the drug to delete: ")
    drugs = read_file('drugs.txt')
    found = False
    for i, drug in enumerate(drugs):
        if drug.startswith(drug_name):
            del drugs[i]
            write_file('drugs.txt', drugs)
            print("Drug deleted successfully!")
            found = True
            break
    if not found:
        print("Drug not found.")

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
