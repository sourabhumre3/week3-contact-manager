import json
import os

# File name
FILE_NAME = "contacts.json"

# Main dictionary
contacts = {}

# ------------------ Validation Functions ------------------

def validate_name(name):
    if name.strip() == "":
        return False
    return True

def validate_phone(phone):
    if phone.isdigit() and len(phone) >= 10:
        return True
    return False

# ------------------ File Operations ------------------

def load_contacts():
    global contacts
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                contacts = json.load(file)
        except:
            contacts = {}
    else:
        contacts = {}

def save_contacts():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(contacts, file, indent=4)
    except:
        print("Error saving data!")

# ------------------ CRUD Operations ------------------

def add_contact():
    name = input("Enter name: ").strip().title()

    if not validate_name(name):
        print("Invalid name!")
        return

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter phone number: ").strip()

    if not validate_phone(phone):
        print("Invalid phone number!")
        return

    email = input("Enter email: ").strip()
    address = input("Enter address: ").strip()

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }

    save_contacts()
    print("Contact added successfully!")

# ------------------------------------------------------

def search_contact():
    keyword = input("Enter name to search: ").strip().lower()
    found = False

    for name, details in contacts.items():
        if keyword in name.lower():
            print(f"\nName: {name}")
            print(f"Phone: {details['phone']}")
            print(f"Email: {details['email']}")
            print(f"Address: {details['address']}")
            found = True

    if not found:
        print("No matching contact found!")

# ------------------------------------------------------

def update_contact():
    name = input("Enter contact name to update: ").strip().title()

    if name not in contacts:
        print("Contact not found!")
        return

    print("Leave blank to keep old value")

    phone = input("New phone: ").strip()
    email = input("New email: ").strip()
    address = input("New address: ").strip()

    if phone:
        if validate_phone(phone):
            contacts[name]["phone"] = phone
        else:
            print("Invalid phone, skipped!")

    if email:
        contacts[name]["email"] = email

    if address:
        contacts[name]["address"] = address

    save_contacts()
    print("Contact updated!")

# ------------------------------------------------------

def delete_contact():
    name = input("Enter contact name to delete: ").strip().title()

    if name not in contacts:
        print("Contact not found!")
        return

    confirm = input("Are you sure? (y/n): ").lower()

    if confirm == "y":
        del contacts[name]
        save_contacts()
        print("Contact deleted!")
    else:
        print("Cancelled.")

# ------------------------------------------------------

def display_all():
    if not contacts:
        print("No contacts available!")
        return

    print("\n--- Contact List ---")
    for name, details in contacts.items():
        print(f"\nName: {name}")
        print(f"Phone: {details['phone']}")
        print(f"Email: {details['email']}")
        print(f"Address: {details['address']}")

# ------------------ Menu ------------------

def menu():
    load_contacts()

    while True:
        print("\n===== Contact Manager =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Display All")
        print("6. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            display_all()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

# ------------------ Run Program ------------------

if __name__ == "__main__":
    menu()