# Lath Kimhorth
#Task 18

FILENAME = "contacts.txt"

def view_contact():
    """Reads and displays all saved contacts from contacts.txt."""
    try:
        with open(FILENAME, "r") as file:
            contacts = file.readlines()
            if not contacts:
                print("No contacts found.")
                return

            for line in contacts:
            
                if "," in line:
                    username , phone = line.strip().split(",")
                    print(f"Username: {username}, Phone: {phone}")
    except FileNotFoundError:
        print("Contact list is currently empty (contacts.txt not found).")


def create_contact():
    """Prompts user for details and appends a new contact to contacts.txt."""
    username = input("Enter Username: ")
    phone = input("Enter Phone Number: ")
    

    with open(FILENAME, "a") as file:
        file.write(f"{username},{phone}\n")
        
    print("New contact created successfully!!!")


def main():
    """Main menu loop."""
    while True:
        print("\n1/. View Contacts")
        print("2/. Save Contact")
        print("3/. Exit")

        choice = input("Enter Choice (1-3): ")

        match choice:
            case "1":
                view_contact()
            case "2":
                create_contact()
            case "3":
                print("Exiting Program...")
                break
            case _:
                print("INVALID")


if __name__ == "__main__":
    main()