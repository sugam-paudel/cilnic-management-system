import re
from datetime import datetime

def validate_input(prompt, pattern, error_message):
    """Prompt the user for input until it matches the provided regex pattern."""
    while True:
        value = input(prompt).strip()
        if re.match(pattern, value):
            return value
        else:
            print(error_message)

def validate_amount(prompt):
    """Validate amount to be a valid number with up to two decimal places."""
    return validate_input(prompt, r"^\d+(\.\d{2})?$", "Amount should be a valid number with up to two decimal places.")


def validate_id_number(prompt):
    """Validate ID/Passport Number. Example pattern: alphanumeric and length 5-15 characters."""
    return validate_input(prompt, r"^[A-Za-z0-9]{5,15}$", "ID/Passport Number should be alphanumeric and 5-15 characters long.")

def validate_medical_result(prompt):
    """Validate medical result entry. Assuming it's a free text but non-empty."""
    return validate_input(prompt, r"^.+$", "Medical result cannot be empty.")

def validate_certification_details(prompt):
    """Validate medical certification details. Assuming it's a free text but non-empty."""
    return validate_input(prompt, r"^.+$", "Certification details cannot be empty.")


def validate_name(prompt):
    """Validate name to contain only letters and spaces."""
    return validate_input(prompt, r"^[A-Za-z\s]+$", "Name should contain only letters and spaces.")

def validate_email(prompt):
    """Validate email to ensure it ends with specified domains."""
    return validate_input(prompt, r"^[\w\.-]+@(gmail\.com|hotmail\.com|yahoo\.com)$", 
                         "Invalid Email! Email should end with @gmail.com, @hotmail.com, or @yahoo.com.")

def validate_contact(prompt):
    """Validate contact number to be exactly 10 digits long."""
    return validate_input(prompt, r"^\d{10}$", "Contact number should contain exactly 10 digits.")

def validate_gender(prompt):
    """Validate gender to be either M or F."""
    return validate_input(prompt, r"^[MF]$", "Gender should be either M or F.")

def validate_passport_number(prompt):
    """Validate passport number to be alphanumeric and 6 to 9 characters long."""
    return validate_input(prompt, r"^[A-Za-z0-9]{6,9}$", "Passport number should be alphanumeric and 6 to 9 characters long.")

def validate_dob(prompt):
    """Validate date of birth to be in the format YYYY-MM-DD and a valid date."""
    while True:
        dob = input(prompt).strip()
        try:
            datetime.strptime(dob, "%Y-%m-%d")
            return dob
        except ValueError:
            print("Date of birth should be in YYYY-MM-DD format.")

def validate_age(prompt):
    """Validate age to be a positive integer."""
    return validate_input(prompt, r"^\d+$", "Age should be a positive integer.")

def validate_drug_name(prompt):
    """Validate drug name to ensure it's non-empty."""
    return validate_input(prompt, r"^.+$", "Drug name cannot be empty.")
