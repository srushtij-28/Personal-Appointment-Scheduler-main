from datetime import datetime
from storage import initialize_storage
from appointment_manager import (
    add_appointment,
    get_all_appointments,
    search_appointments,
    get_appointments_by_date,
    update_appointment_status,
    delete_appointment,
    get_upcoming_appointments,
    validate_date,
    validate_time,
    VALID_STATUSES
)
from reports import (
    get_appointment_summary,
    get_monthly_summary
)


def display_appointments(appointments):
    if not appointments:
        print("\nNo appointments found.")
        return

    print("\n" + "=" * 55)
    print("                APPOINTMENT RECORDS")
    print("=" * 55)

    for item in appointments:
        print(f"\nAppointment ID : {item['id']}")
        print(f"Name           : {item['name']}")
        print(f"Date           : {item['date']}")
        print(f"Time           : {item['time']}")
        print(f"Location       : {item['location']}")
        print(f"Purpose        : {item['purpose']}")
        print(f"Status         : {item['status']}")
        print("-" * 55)


def add_new_appointment():
    print("\n--- ADD NEW APPOINTMENT ---")

    name = input("Enter person name: ").strip()
    appointment_date = input("Enter date (YYYY-MM-DD): ").strip()
    appointment_time = input("Enter time (HH:MM, 24-hour): ").strip()
    location = input("Enter location: ").strip()
    purpose = input("Enter appointment purpose: ").strip()

    if not all([name, appointment_date, appointment_time,
                location, purpose]):
        print("All fields are required.")
        return

    if not validate_date(appointment_date):
        print("Invalid date. Use YYYY-MM-DD.")
        return

    if not validate_time(appointment_time):
        print("Invalid time. Use HH:MM in 24-hour format.")
        return

    appointment = add_appointment(
        name,
        appointment_date,
        appointment_time,
        location,
        purpose
    )

    print("\nAppointment added successfully!")
    print(f"Appointment ID: {appointment['id']}")


def view_all_appointments():
    display_appointments(get_all_appointments())


def search_appointment_records():
    keyword = input(
        "\nEnter name, location or purpose to search: "
    ).strip()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    display_appointments(search_appointments(keyword))


def view_appointments_by_date():
    appointment_date = input("Enter date (YYYY-MM-DD): ").strip()

    if not validate_date(appointment_date):
        print("Invalid date format.")
        return

    results = get_appointments_by_date(appointment_date)
    display_appointments(results)


def view_upcoming_appointments():
    print("\n--- UPCOMING APPOINTMENTS ---")
    display_appointments(get_upcoming_appointments())


def change_appointment_status():
    print("\n--- UPDATE APPOINTMENT STATUS ---")

    try:
        appointment_id = int(input("Enter appointment ID: "))

        if appointment_id <= 0:
            print("Appointment ID must be positive.")
            return

    except ValueError:
        print("Please enter a valid appointment ID.")
        return

    print("\nAvailable statuses:")
    for index, status in enumerate(VALID_STATUSES, start=1):
        print(f"{index}. {status}")

    choice = input("Select status: ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= len(VALID_STATUSES):
        print("Invalid status selection.")
        return

    status = VALID_STATUSES[int(choice) - 1]

    if update_appointment_status(appointment_id, status):
        print("Appointment status updated successfully.")
    else:
        print("Appointment ID not found.")


def remove_appointment():
    print("\n--- DELETE APPOINTMENT ---")

    try:
        appointment_id = int(input("Enter appointment ID: "))

        if appointment_id <= 0:
            print("Appointment ID must be positive.")
            return

    except ValueError:
        print("Please enter a valid appointment ID.")
        return

    confirmation = input(
        "Are you sure you want to delete it? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    if delete_appointment(appointment_id):
        print("Appointment deleted successfully.")
    else:
        print("Appointment ID not found.")


def show_summary():
    summary = get_appointment_summary()

    print("\n--- APPOINTMENT SUMMARY ---")
    print(f"Total Appointments     : {summary['total']}")
    print(f"Scheduled Appointments : {summary['scheduled']}")
    print(f"Completed Appointments : {summary['completed']}")
    print(f"Cancelled Appointments : {summary['cancelled']}")


def show_monthly_summary():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month. Use YYYY-MM.")
        return

    summary = get_monthly_summary(month)

    print(f"\n--- MONTHLY SUMMARY: {month} ---")
    print(f"Total Appointments     : {summary['total']}")
    print(f"Scheduled Appointments : {summary['scheduled']}")
    print(f"Completed Appointments : {summary['completed']}")
    print(f"Cancelled Appointments : {summary['cancelled']}")


def main():
    initialize_storage()

    while True:
        print("\n======================================")
        print("       PERSONAL APPOINTMENT SCHEDULER")
        print("======================================")
        print("1. Add Appointment")
        print("2. View All Appointments")
        print("3. Search Appointments")
        print("4. View Appointments by Date")
        print("5. View Upcoming Appointments")
        print("6. Update Appointment Status")
        print("7. Delete Appointment")
        print("8. Appointment Summary")
        print("9. Monthly Summary")
        print("10. Exit")
        print("======================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_new_appointment()
        elif choice == "2":
            view_all_appointments()
        elif choice == "3":
            search_appointment_records()
        elif choice == "4":
            view_appointments_by_date()
        elif choice == "5":
            view_upcoming_appointments()
        elif choice == "6":
            change_appointment_status()
        elif choice == "7":
            remove_appointment()
        elif choice == "8":
            show_summary()
        elif choice == "9":
            show_monthly_summary()
        elif choice == "10":
            print("\nThank you for using Appointment Scheduler!")
            break
        else:
            print("\nInvalid choice. Please select 1 to 10.")


if __name__ == "__main__":
    main()
