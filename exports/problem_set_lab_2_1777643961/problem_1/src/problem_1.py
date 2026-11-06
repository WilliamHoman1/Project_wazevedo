def print_login_message(user, balance):
    """Update this docstring!"""
    print("Big Bank Incorporated 🏦")
    print("Welcome " + user + "!")
    print("Your balance is: " + str(balance))
    print("")
    print("Press any key to continue...")
    return None


if __name__ == "__main__":
    print_login_message("Bob", 500)
    print_login_message("Alice", 1000)