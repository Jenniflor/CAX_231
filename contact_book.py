#Defining a function to get a valid name from the user. It checks for non-empty input and ensures the length is within specified minimum and maximum limits. The function will keep prompting the user until a valid name is entered.
def get_valid_name(label: str, min_len: int = 2, max_len: int = 20) -> str:
    while True:
        name = input(f"Enter the contact's {label}: ").strip()
        if not name:
            print(f"{label.capitalize()} cannot be empty. Please try again.")
        elif len(name) < min_len:
            print(f"{label.capitalize()} must be at least {min_len} characters long. Please try again.")
        elif len(name) > max_len:
            print(f"{label.capitalize()} cannot exceed {max_len} characters. Please try again.")
        else:
            print(f"{label.capitalize()}: {name} is valid.")
            return name

#Defining a function to create a full name by combining first and last names. It takes two string inputs and returns a formatted full name.
def create_full_name(first_name: str, last_name: str) -> str:
    return f"{first_name} {last_name}"

#Defining a function to get a valid phone number from the user. It checks for non-empty input, ensures the input contains only digits, and verifies that the length does not exceed a specified maximum. The function will keep prompting the user until a valid phone number is entered.
def get_valid_phone(max_len: int = 10) -> str:
    """Prompts until the user enters a non-empty, digits-only phone string within max_len."""
    while True:
        try:
            phone = input(f"Enter the contact's phone number (digits only, no letters, spaces, or symbols {max_len}): ").strip()
            if not phone:
                raise ValueError("Phone number cannot be empty.")
            if not phone.isdigit():
                raise ValueError("Phone number must contain digits only (no letters, spaces, or symbols).")
            if len(phone) > max_len:
                raise ValueError(f"Phone number cannot exceed {max_len} digits.")
            return phone
        except ValueError as error:
            print(f"Invalid phone number: {error} Please try again.")
#Function to get a valid email address from the user. Checking for the presence of "@" and ".com" in the email, ensuring it has a local part and a domain part. It prompts the user until a valid email is entered.
def get_valid_email() -> str:
    while True:
        try:
            email = input("Enter the contact's email address: ").strip().lower()
            if not email:
                raise ValueError("Email address cannot be empty.")
            if "@" not in email or not email.endswith(".com"):
                raise ValueError("Email must contain '@' and end with '.com'.")
            local_part, domain_part = email.split("@", 1)
            if not local_part or len(domain_part) <= 4:
                raise ValueError("Email must include a name and domain ending in '.com'.")
            return email
        except ValueError as error:
            print(f"Invalid email: {error} Please try again.")

#Function to display contacts in the order they were added (creation order). It iterates through the contacts dictionary and prints each contact's name and details. If the contact book is empty, it informs the user accordingly.
def show_creation_order(contacts: dict) -> None:
    print("\n--- Contacts (Creation / Last-Added Order) ---")
    if not contacts:
        print("No contacts in list.")
        return
    for name, details in contacts.items():
        print(f"{name}: {details}")

#Function to display contacts in alphabetical order (A-Z) by name. It sorts the contacts dictionary by keys (names) and prints them in a formatted manner. If the contact book is empty, it informs the user accordingly.
def show_alphabetical_order(contacts: dict) -> None:
    print("\n--- Contacts (Alphabetical Order A-Z) ---")
    if not contacts:
        print("No contacts in list.")
        return
    sorted_contacts = sorted(contacts.items(), key=lambda item: item[0].lower()) # Use of key=lambda for case-insensitive sorting
    for name, details in sorted_contacts:
        print(f"{name}: {details}")
#Function to delete a contact by name if it exists in the contacts dictionary. It prompts the user for the name, checks if it exists, and deletes it if found. If the contact book is empty or the name is not found, it provides appropriate feedback.
def delete_contact(contacts: dict) -> None:
    """Deletes a contact by name if it exists in the contacts dictionary."""
    if not contacts:
        print("Your contact book is empty. Nothing to delete.")
        return

    name_to_delete = input("Enter the full name of the contact to delete: ").strip().title()

    if not name_to_delete:
        print("Name cannot be empty. Returning to menu.")
    elif name_to_delete in contacts:
        del contacts[name_to_delete]
        print(f"'{name_to_delete}' has been deleted.")
    else:
        print(f"'{name_to_delete}' was not found in your contacts.")
#Function to search for a contact by name (case-insensitive partial or exact match)
def search_contact(contacts: dict) -> None:
#Searches contacts by name (case-insensitive partial or exact match).
    if not contacts:
        print("Your contact book is empty. Nothing to search.")
        return
    query = input("Enter a name (or part of a name) to search: ").strip().lower()
    if not query:
        print("Search cannot be empty.")
        return

    found = False
    for name, details in contacts.items():
        if query in name.lower():
            print(f"Match found -> {name}: {details}")
            found = True

    if not found:
        print(f"No contact found matching '{query}'.")
# With a main guard, this code will only execute when the script is run directly, not when imported as a module. Using the previously defined functions, it prompts the user for contact details, validates them, and manages a contact book. It also displays the contacts in both creation order and alphabetical order.        
if __name__ == "__main__":
    contacts = {
        "Mara Lin": ("5555056060", "mara.lin@studio.com"),
        "Alisha Johnson": ("5551012020", "alisha.johnson@example.com"),
        "Charlie Rivera": ("5553034040", "charlie.rivera@company.com"),
    }

    first_name = get_valid_name("first name")
    last_name = get_valid_name("last name")
    full_name = create_full_name(first_name, last_name).title()
    print(f"Hi, {full_name}!")

    if full_name in contacts:
        print(f"'{full_name}' already exists in contacts.")
    else:
        phone = get_valid_phone()
        email = get_valid_email()
        contacts[full_name] = (phone, email)
        print(f"Added '{full_name}' to contacts.")

    show_alphabetical_order(contacts)
    #Question 1 to delete a contact by name if it exists in the contacts dictionary
    choice1 = input("\nFrom the contact list, is there any contact you want to delete? (Y/N): ").strip().upper()

    if choice1 == "Y":
            delete_contact(contacts)
    elif choice1 == "N":
            print("No contact deleted.")
    else:
         print("Invalid choice. Please enter Y or N.")

    choice2 = input("\nDo you want to search for a contact? (Y/N): ").strip().upper()
#Question 2 to search for a contact by name (case-insensitive partial or exact match)
    if choice2 == "Y":
        search_contact(contacts)
    elif choice2 == "N":
        print("No search performed.")
    else:
        print("Invalid choice. Please enter Y or N.")
    print("\n--- End of Contact Book Program ---")