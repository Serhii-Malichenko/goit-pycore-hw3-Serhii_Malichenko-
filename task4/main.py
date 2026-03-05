# Possible improvements:
# - Add saving contacts to file
# - Add phone validation
# - Add search by partial name

from parser import parse_input
from handlers import (
    add_contact,
    change_contact,
    find_contact,
    delete_contact,
    show_all,
    show_help,
)


def main():
    contacts = {}

    print("Welcome to the assistant bot!")
    print("Type 'help' to see available commands.")

    COMMANDS = {
        "add": add_contact,
        "change": change_contact,
        "find": find_contact,
        "delete": delete_contact,
    }

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if not command:
            continue

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        if command == "help":
            print(show_help())
            continue

        if command == "all":
            print(show_all(contacts))
            continue

        if command in COMMANDS:
            print(COMMANDS[command](args, contacts))
        else:
            print("Invalid command. Type 'help' to see available commands.")


if __name__ == "__main__":
    main()