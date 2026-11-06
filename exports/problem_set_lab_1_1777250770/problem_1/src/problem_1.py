""" Guest Log System"""

import inspect


def update_log(log_entry, log_file):
    """Update this docstring!"""
    return None # Placeholder


def start_guest_log():
    print(inspect.cleandoc("""
     Guest Log System 📝
     Welcome to the Guest Log System!
     
     First, type in the name of the file you would
     like to record guest logs in. For example:
     
     guest_log.txt

     Then, you will be prompted to enter logs.
     Type exit to exit the program. Otherwise,
     type in a log entry for a guest and indicate
     if they checked-in or out of the hotel.
     """) + "\n")
    log_file = input("Enter a file name to save the guest log: ")
    while True:
        log_entry = input("Enter a log entry or type exit: ")
        if log_entry.strip().startswith("exit"):
            break # Exits the loop
        else:
            update_log(log_entry, log_file)
    print("Thank you for using the Guest Log System.")


def main():
    start_guest_log()


if __name__ == "__main__":
    main()