from collections import Counter
from storage import load_appointments


def get_appointment_summary():
    appointments = load_appointments()

    status_counts = Counter(
        item["status"] for item in appointments
    )

    return {
        "total": len(appointments),
        "scheduled": status_counts.get("Scheduled", 0),
        "completed": status_counts.get("Completed", 0),
        "cancelled": status_counts.get("Cancelled", 0)
    }


def get_monthly_summary(month):
    appointments = [
        item for item in load_appointments()
        if item["date"].startswith(month)
    ]

    return {
        "month": month,
        "total": len(appointments),
        "scheduled": sum(
            item["status"] == "Scheduled" for item in appointments
        ),
        "completed": sum(
            item["status"] == "Completed" for item in appointments
        ),
        "cancelled": sum(
            item["status"] == "Cancelled" for item in appointments
        )
    }
