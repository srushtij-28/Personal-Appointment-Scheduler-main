from datetime import datetime
from storage import load_appointments, save_appointments

VALID_STATUSES = ["Scheduled", "Completed", "Cancelled"]


def validate_date(date_value):
    try:
        datetime.strptime(date_value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_time(time_value):
    try:
        datetime.strptime(time_value, "%H:%M")
        return True
    except ValueError:
        return False


def add_appointment(name, appointment_date, appointment_time,
                    location, purpose):

    appointments = load_appointments()

    appointment_id = max(
        (item.get("id", 0) for item in appointments),
        default=0
    ) + 1

    appointment = {
        "id": appointment_id,
        "name": name,
        "date": appointment_date,
        "time": appointment_time,
        "location": location,
        "purpose": purpose,
        "status": "Scheduled",
        "created_at": datetime.now().isoformat(timespec="seconds")
    }

    appointments.append(appointment)
    save_appointments(appointments)

    return appointment


def get_all_appointments():
    return sorted(
        load_appointments(),
        key=lambda item: (item["date"], item["time"])
    )


def search_appointments(keyword):
    keyword = keyword.casefold()

    return [
        item for item in get_all_appointments()
        if keyword in item["name"].casefold()
        or keyword in item["purpose"].casefold()
        or keyword in item["location"].casefold()
    ]


def get_appointments_by_date(appointment_date):
    return [
        item for item in get_all_appointments()
        if item["date"] == appointment_date
    ]


def update_appointment_status(appointment_id, status):
    if status not in VALID_STATUSES:
        return False

    appointments = load_appointments()

    for item in appointments:
        if item["id"] == appointment_id:
            item["status"] = status
            save_appointments(appointments)
            return True

    return False


def delete_appointment(appointment_id):
    appointments = load_appointments()

    updated_appointments = [
        item for item in appointments
        if item["id"] != appointment_id
    ]

    if len(updated_appointments) == len(appointments):
        return False

    save_appointments(updated_appointments)
    return True


def get_upcoming_appointments():
    now = datetime.now()
    upcoming = []

    for item in get_all_appointments():
        if item["status"] != "Scheduled":
            continue

        appointment_datetime = datetime.strptime(
            f"{item['date']} {item['time']}",
            "%Y-%m-%d %H:%M"
        )

        if appointment_datetime >= now:
            upcoming.append(item)

    return upcoming
