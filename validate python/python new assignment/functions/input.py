import os
import re


DATA_DIR = 'data/'

def initialize_files():
   
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
   
    initialize_users()

def initialize_users():
    
    users = [
        ('receptionist', 'rec123', 'receptionist'),
        ('doctor', 'doc123', 'doctor'),
        ('pharmacist', 'pharm123', 'pharmacist'),
        ('cashier', 'cash123', 'cashier')
    ]
 
    print("Initializing users:")
    for username, password, role in users:
        print(f"User: {username}, Password: {password}, Role: {role}")

def read_file(file_name):
   
    return []

def write_file(file_name, lines):
    
    pass

def append_to_file(file_name, line):
  
    pass

def validate_login(username, password, role):
    
    users = [
        ('receptionist', 'rec123', 'receptionist'),
        ('doctor', 'doc123', 'doctor'),
        ('pharmacist', 'pharm123', 'pharmacist'),
        ('cashier', 'cash123', 'cashier')
    ]
    for stored_username, stored_password, stored_role in users:
        if stored_username == username and stored_password == password and stored_role == role:
            return True
    return False

def validate_input(prompt, pattern, error_message):
    while True:
        user_input = input(prompt)
        if re.match(pattern, user_input):
            return user_input
        else:
            print(error_message)

if __name__ == "__main__":
    initialize_files()
    
