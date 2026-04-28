from tickets import create_ticket, view_tickets, close_ticket
from monitor import monitor_system
from reports import generate_report
from itil import problem_management

def main():
    while True:
        print("\n===== SMART IT SERVICE DESK =====")
        print("1. Create Ticket")
        print("2. View Tickets")
        print("3. Close Ticket")
        print("4. Monitor System")
        print("5. Generate Report")
        print("6. Problem Management")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            emp = input("Name: ")
            dept = input("Dept: ")
            issue = input("Issue: ")
            cat = input("Category: ")
            create_ticket(emp, dept, issue, cat)

        elif choice == "2":
            view_tickets()

        elif choice == "3":
            tid = int(input("Ticket ID: "))
            close_ticket(tid)

        elif choice == "4":
            monitor_system()

        elif choice == "5":
            generate_report()

        elif choice == "6":
            problem_management()

        elif choice == "7":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

# IMPORTANT LINE 👇
if __name__ == "__main__":
    main()