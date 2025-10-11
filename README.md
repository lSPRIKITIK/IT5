Payroll Management System (with Employee & Attendance Features)

A desktop-based Payroll Management System built using Python (PyQt6) and SQLite3.
This project provides an intuitive graphical interface for employers to manage employees, record attendance logs, and automatically compute payroll based on logged working hours and attendance records.

Project Structure
Payroll_Management_System/
│
├── Employer/
│   ├── Add.py
│   ├── Clearer.py
│   ├── Database.py
│   ├── Emain.py
│   ├── EmployerGUI.py
│   ├── Fire.py
│   ├── Load_table.py
│   ├── Search.py
│   ├── SheetStyle.py
│   ├── calculate_pay.py
│
└── Attendance/
    ├── Add_attendance.py
    ├── Attendance_Load_Table.py
    └── AttendanceGUI.py

Overview

This system is designed to streamline payroll operations by combining three core functions:

Employee Management – maintain and update employee records.

Attendance Tracking – record daily logs such as IN, OUT, BREAK, RETURNED, and EXCEEDED BREAK.

Automated Payroll Calculation – compute gross pay and total hours worked based on attendance records.

All data is stored locally using SQLite3 (employees.db) and presented via a modern PyQt6 GUI.

Main Components
1. Database.py
Handles all database operations using SQLite3.
Automatically creates three tables:
Employee – ID, Name, Gender, Date Started, Position
Attendance – Employee ID, Date, Time, Log Type
Payroll – Employee ID, Pay Period, Gross Pay, Deductions, Net Pay
Includes CRUD methods for managing employees, attendance, and payroll data.

2. EmployerGUI.py

Defines the Employer Window — the main interface for managing employees and payroll.
Features:
Add / Update employee records
Delete (Fire) employees
Search employees by name or ID
View employee data in a table
Calculate payroll automatically
Navigate to the Attendance Page

3. Add.py

Implements emp_add for adding or editing employee records.
Validates user input before saving to the database.

4. Clearer.py
Contains clear, which resets all input fields and UI elements after an action (add, update, delete).

5. Fire.py
Implements emp_fire for removing employees from the system.
Includes confirmation prompts and table refresh after deletion.

6. Search.py
Provides search functionality to find employees by name or ID.

7. Load_table.py
Loads employee records into the GUI table, refreshing whenever changes occur.

8. calculate_pay.py
Handles payroll computation.
It calculates each employee’s total worked hours, deducts break excess time, and multiplies by an hourly rate to generate gross pay.
Results are displayed in a payroll table.

9. SheetStyle.py
Contains all custom stylesheet definitions for a consistent and professional GUI appearance.
Styles buttons, tables, and panels using CSS-like PyQt6 syntax.

10. Emain.py
The main entry point for launching the Employer interface.
Initializes the PyQt6 application, sets window color theme, and opens the employer_window.

🕒 Attendance Module
1. AttendanceGUI.py
Defines the Attendance Window, where attendance logs are managed.
Key Features:
Record attendance (IN, OUT, BREAK, RETURNED, EXCEEDED BREAK)
Real-time date and time updates
Color-coded log records for readability
Search attendance records by ID or name
Switch back to the Employer Page

2. Add_attendance.py
Handles the logic for recording attendance events.
Rules implemented:
First log of the day → IN
Maximum of 2 breaks per day
Breaks longer than 30 minutes → EXCEEDED BREAK
Employees must log OUT after finishing their workday
Each log is validated and saved automatically to the Attendance table.

3. Attendance_Load_Table.py
   
Displays all attendance logs in a color-coded table for easy visual tracking:
IN → Green
BREAK → Orange
RETURNED → Yellow
OUT → Light Yellow
EXCEEDED BREAK → Red
 Database File
 
File: employees.db
Automatically generated upon first run.
Contains three interlinked tables:
Employee
Attendance
Payroll
All data is synchronized based on Employee ID.
Technologies Used
Component	Technology
Language	Python 3.10+
GUI Framework	PyQt6
Database	SQLite3
Date & Time	datetime, QDate, QTime
Styling	Custom PyQt6 Stylesheets

Payroll Calculation Logic
Attendance logs are fetched for each employee.
Total working time = OUT - IN, minus any excess break duration.
Breaks longer than 30 minutes deduct the extra minutes from total hours.
Final Pay = Total Hours × Hourly Rate.


How to Run
Install dependencies:
pip install PyQt6
Run the main program:
python Employer/Emain.py
The Employer Page will open, with access to both the Employee Management and Attendance Tracking modules.

