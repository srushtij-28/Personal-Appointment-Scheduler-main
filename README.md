
# Personal Appointment Scheduler

A Python command-line application for scheduling and managing personal appointments.

## Features

- Add appointments.
- Automatically generate appointment IDs.
- View all appointments.
- Search appointments by name, location or purpose.
- Filter appointments by date.
- View upcoming appointments.
- Update appointment status.
- Delete appointments.
- Generate appointment summaries.
- Generate monthly summaries.
- Store appointment records in JSON.

## Technologies Used

- Python 3
- JSON
- File Handling
- Functions
- Modules
- Exception Handling
- Date and Time

## Project Structure

```text
Personal_Appointment_Scheduler/
│
├── main.py
├── appointment_manager.py
├── storage.py
├── reports.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── data/
    └── appointments.json
```

## Installation

1. Install Python 3.10 or later.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.

## Run the Project

```bash
python main.py
```

No external packages are required.

## Example Workflow

1. Select Add Appointment.
2. Enter the person's name.
3. Enter the appointment date.
4. Enter the appointment time.
5. Enter the location.
6. Enter the appointment purpose.
7. View All Appointments.
8. Update the appointment status after the meeting.
9. Generate an appointment summary.

## Sample Appointment

```text
===========================================
           APPOINTMENT RECORDS
===========================================

Appointment ID : 1
Name           : Rahul
Date           : 2026-12-10
Time           : 11:30
Location       : Mumbai
Purpose        : Project Discussion
Status         : Scheduled

-------------------------------------------
```

## Appointment Status

- Scheduled
- Completed
- Cancelled

## Future Improvements

- Add appointment reminders.
- Add email notifications.
- Create a Tkinter graphical interface.
- Export appointments to PDF.
- Add calendar integration.
- Add recurring appointments.

## Data Storage

Appointment records are stored locally in:

`data/appointments.json`

The data file is excluded from Git to protect personal appointment information.

## Author

Python Developer

