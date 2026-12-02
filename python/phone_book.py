
# Interactive Phone Book Application

# Dictionary for storing contacts and their phone numbers
phone_book = {
    "sara": ["09011111111"]
}

# Main menu
menu_text = """
--- Phone Book ---
1 - Add a new contact
2 - Add a phone number to an existing contact
3 - Search for a contact's phone number
4 - Delete a contact
5 - Show the number of contacts
6 - Exit
"""

# Main program loop
while True:
    # Get user's choice
    user_choice = input(menu_text)

    # Check if the user wants to exit
    if user_choice == "6" or user_choice == "":
        print("Goodbye!")
        break

    # Initialize the result message
    result_message = ""

    # Option 1: Add a new contact
    if user_choice == "1":
        name = input("Enter contact name: ")

        if name in phone_book:
            result_message = "A contact with this name already exists."
        else:
            number = input("Enter phone number: ")
            phone_book[name] = [number]
            result_message = "Contact added successfully."

    # Option 2: Add a phone number to an existing contact
    elif user_choice == "2":
        name = input("Enter contact name: ")

        if name not in phone_book:
            result_message = "Contact not found."
        else:
            number = input("Enter the new phone number: ")
            phone_book[name].append(number)
            result_message = "Phone number added successfully."

    # Option 3: Search for a contact's phone number
    elif user_choice == "3":
        name = input("Enter contact name: ")

        if name in phone_book:
            result_message = str(phone_book[name])
        else:
            result_message = "Contact not found."

    # Option 4: Delete a contact
    elif user_choice == "4":
        name = input("Enter contact name: ")

        if name in phone_book:
            del phone_book[name]
            result_message = "Contact deleted successfully."
        else:
            result_message = "Contact not found."

    # Option 5: Show the number of contacts
    elif user_choice == "5":
        result_message = "Number of contacts: " + str(len(phone_book))

    # Handle invalid input
    else:
        result_message = "Invalid choice. Please enter a number between 1 and 6."

    # Ask the user if they want to continue
    result_message += " - Do you want to continue? (yes/no): "

    # Get user's response
    cont = input(result_message)

    if cont.lower() == "no" or cont == "":
        print("Goodbye!")
        break
