import database

database.create_tables()

while True:

    print("\n--- HOSTEL RECORDS MANAGEMENT ---")
    print("1. Add Resident")
    print("2. Allot Room")
    print("3. Mark Fee Paid") 
    print("4. List Pending Fees")
    print("5. View Residents")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            database.add_resident(name, phone)
            print("Resident added successfully")

        elif choice == 2:
            rid = int(input("Enter resident ID: "))
            room = int(input("Enter room number: "))
            database.allot_room(rid, room)

        elif choice == 3:
            rid = int(input("Enter resident ID: "))
            database.mark_paid(rid)

        elif choice == 4:
            database.pending_fees()

        elif choice == 5:
            database.list_residents()

        elif choice == 6:
            print("Thank you!")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter valid input")

    except Exception as e:
        print("Error:", e)