def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError:
            return "Give me first name, last name and phone please."

        except KeyError:
            return "Contact not found."

        except IndexError:
            return "Enter the argument for the command."
        
        except Exception:
            return "Unexpected error occurred."

    return inner


@input_error
def add_contact(args, contacts):
    first_name, last_name, phone = args
    full_name = f"{first_name} {last_name}"

    if full_name in contacts:
        return "Contact already exists."

    contacts[full_name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    first_name, last_name, phone = args
    full_name = f"{first_name} {last_name}"

    if full_name not in contacts:
        raise KeyError

    contacts[full_name] = phone
    return "Contact updated."


@input_error
def find_contact(args, contacts):
    first_name, last_name = args
    full_name = f"{first_name} {last_name}"

    if full_name not in contacts:
        raise KeyError

    return contacts[full_name]


@input_error
def delete_contact(args, contacts):
    first_name, last_name = args
    full_name = f"{first_name} {last_name}"

    if full_name not in contacts:
        raise KeyError

    del contacts[full_name]
    return "Contact deleted."


def show_all(contacts):
    if not contacts:
        return "No contacts saved."

    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def show_help():
    return (
        "Available commands:\n"
        "add <first_name> <last_name> <phone>\n"
        "change <first_name> <last_name> <phone>\n"
        "find <first_name> <last_name>\n"
        "delete <first_name> <last_name>\n"
        "all\n"
        "help\n"
        "exit / close"
    )