from contacts_manager import validate_name, validate_phone

print("Running Tests...")

print(validate_name("Sourabh"))     # True
print(validate_phone("9876543210")) # True
print(validate_phone("123"))        # False