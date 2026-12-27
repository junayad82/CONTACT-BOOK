import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "contacts.json"


def load_contacts():
    """Load contacts from the JSON file."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            contacts = json.load(file)
            return contacts if isinstance(contacts, list) else []
    except (json.JSONDecodeError, OSError):
        print("Could not read the contacts file.")
        return []


def save_contacts(contacts):
    """Save contacts to the JSON file."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=2)
    except OSError as error:
        print(f"Could not save contacts: {error}")


def add_contact(contacts):
    """Add a new contact."""
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()

    if not name or not phone:
        print("Name and phone number cannot be empty.")
        return

    contacts.append({"name": name, "phone": phone})
    save_contacts(contacts)
    print("Contact added.")


def show_contacts(contacts):
    """Display all contacts."""
    if not contacts:
        print("No contacts saved.")
        return

    print("\nSaved Contacts")
    print("-" * 30)

    for number, contact in enumerate(contacts, start=1):
        print(f"{number}. {contact['name']} — {contact['phone']}")


def search_contact(contacts):
    """Search contacts by name."""
    query = input("Enter a name to search: ").strip().lower()

    if not query:
        print("Search text cannot be empty.")
        return

    matches = [
        contact for contact in contacts
        if query in contact["name"].lower()
    ]

    if not matches:
        print("No matching contact found.")
        return

    print("\nSearch Results")
    for contact in matches:
        print(f"{contact['name']} — {contact['phone']}")


def delete_contact(contacts):
    """Delete a contact by its list number."""
    if not contacts:
        print("No contacts to delete.")
        return

    show_contacts(contacts)

    try:
        number = int(input("Enter the contact number to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if number < 1 or number > len(contacts):
        print("That number is not in the contact list.")
        return

    removed = contacts.pop(number - 1)
    save_contacts(contacts)
    print(f"Deleted contact: {removed['name']}")


def main():
    contacts = load_contacts()

    while True:
        print("\n===== Contact Book =====")
        print("1. Add contact")
        print("2. Show all contacts")
        print("3. Search contacts")
        print("4. Delete contact")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            show_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()