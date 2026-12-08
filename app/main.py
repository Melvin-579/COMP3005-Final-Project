from member import member_menu
from trainer import trainer_menu
from admin import admin_menu

def main():
    while True:
        print("\n========= FITNESS CLUB MANAGEMENT =========")
        print("1. Member Management")
        print("2. Trainer Management")
        print("3. Admin")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            member_menu()
        elif choice == "2":
            trainer_menu()
        elif choice == "3":
            admin_menu()
        elif choice == "0":
            print("Exiting Fitness Club Management...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()