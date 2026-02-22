while True:
    print("=== Study Tracker ===")
    print("1. Log new session")
    print("2. View all sessions")
    print("3. Exit")

    choice = input("\nWhat do you want to do? ")

    if choice == "1":
        # log session
        module = input("What module? ")
        topic = input("Which unit? ")
        duration = input("How many mintues? ")

        with open("sessions.txt", "a") as file:
            file.write(f"{module}, {topic}, {duration} minutes\n")
        
        print("\nSession Saved!")

    elif choice == "2":
        # View sessions
        print("\n--- All Your Sessions---")
        with open("sessions.txt", "r") as file:
            content = file.read()
            print(content)
    
    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")

