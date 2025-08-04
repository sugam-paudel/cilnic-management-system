from functions.input import initialize_files, validate_login
from functions.receptionist import receptionist_menu
from functions.doctor import doctor_menu
from functions.pharmacist import pharmacist_menu
from functions.cashier import cashier_menu

def main():
    initialize_files()

    while True:
        print("\n***************************Clinic Management System************************************")
        print("| Sugam paudel| Bhoj raj basnet|Prakriti regmi|Avinash kumar chaudhary |")
        print(f"| NP069840      | NP069605      | NP069598 | NP069587 |")
        print("\n***************************************************************************************")

        print("1. Login as Receptionist")
        print("2. Login as Doctor")
        print("3. Login as Pharmacist")
        print("4. Login as Cashier")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            login_and_execute('receptionist', receptionist_menu)
        elif choice == '2':
            login_and_execute('doctor', doctor_menu)
        elif choice == '3':
            login_and_execute('pharmacist', pharmacist_menu)
        elif choice == '4':
            login_and_execute('cashier', cashier_menu)
        elif choice == '5':
            print("Exiting the system.")
            break
        else:
            print("Invalid choice. Please try again.")

def login_and_execute(role, menu_function):
    username = input(f"Enter {role} username: ")
    password = input(f"Enter {role} password: ")

    if validate_login(username, password, role):
        print(f"Login successful as {role.capitalize()}.")
        menu_function()
    else:
        print("Invalid credentials. Please try again.")

if __name__ == "__main__":
    main()
