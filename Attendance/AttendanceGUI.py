from PyQt6.QtCore import Qt, QDate, QTime, QTimer
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import (
    QWidget, QMainWindow, QPushButton, QLabel, QLineEdit, QTableWidget,
    QHeaderView, QMessageBox, QTableWidgetItem, QDateEdit, QTimeEdit
)
from Employer.Database import database
from Employer.SheetStyle import stylesheet
from Attendance.Add_attendance import att_add
from Attendance.Attendance_Load_Table import att_load



class attendance_window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.editing_id: int | None = None
        self.db = database()
        self.stylesheet = stylesheet
        self.QMessageBox = QMessageBox
        self.QTableWidgetItem = QTableWidgetItem
        self.Qt = Qt
        self.add_attendance = att_add(self)
        self.load_att = att_load(self)

        # --- Basic Window Setup ---
        self.setWindowTitle("payroll GUI - Attendance Page")
        self.setFixedSize(1100, 550)
        self.setWindowIcon(QIcon("../UMLOGO.png"))
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # --- Left Navigation Panel ---
        self.pages = QWidget(self.central_widget)
        self.pages.setStyleSheet(self.stylesheet.pages_background)
        self.pages.setGeometry(-10, 0, 140, 550)

        self.employer_page = QPushButton("Employer Page", self.central_widget)
        self.employer_page.setStyleSheet(self.stylesheet.not_on_page)
        self.employer_page.setGeometry(3, 15, 120, 30)
        from Employer.EmployerGUI import employer_window
        self.employer_page.clicked.connect(lambda: self.switch_page(employer_window))

        self.attendance_page = QPushButton("Attendance Page", self.central_widget)
        self.attendance_page.setStyleSheet(self.stylesheet.on_page)
        self.attendance_page.setGeometry(3, 50, 140, 30)

        # --- Input Background Panel ---
        self.input_background = QWidget(self.central_widget)
        self.input_background.setStyleSheet(self.stylesheet.input_background)
        self.input_background.setGeometry(150, 120, 295, 350)

        # --- Table Background Bar ---
        self.table_background = QWidget(self.central_widget)
        self.table_background.setStyleSheet(self.stylesheet.emp_background)
        self.table_background.setGeometry(450, 90, 630, 40)
        self.table_label = QLabel("ATTENDANCE RECORDS", self.central_widget)
        self.table_label.setStyleSheet("font-size: 15pt; font-family: 'Arial'; color: white;")
        self.table_label.move(750, 100)

        # --- Table Setup ---
        self.header = ["Emp ID", "Name", "Date", "Time", "Log"]  # Added Log column
        self.table = QTableWidget(self.central_widget)
        self.table.setColumnCount(len(self.header))
        self.table.setHorizontalHeaderLabels(self.header)
        self.table.setGeometry(450, 120, 630, 430)
        self.table.verticalHeader().setVisible(False)
        self.table.setStyleSheet(self.stylesheet.table)
        header_view = self.table.horizontalHeader()
        for i in range(len(self.header)):
            header_view.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)

        # --- Input Fields ---
        label_style = "font-size: 12pt; color: black; font-weight: bold"
        input_style = "font-size: 10pt; font-family: 'Arial'; border: 1px solid #555;"

        # Name
        self.name_label = QLabel("Name:", self.central_widget)
        self.name_label.setStyleSheet(label_style)
        self.name_label.move(155, 150)
        self.name_field = QLineEdit(self.central_widget)
        self.name_field.setPlaceholderText("Employee Name")
        self.name_field.setStyleSheet(input_style)
        self.name_field.setGeometry(290, 150, 150, 25)

        # Date (auto sync with system)
        self.date_label = QLabel("Date:", self.central_widget)
        self.date_label.setStyleSheet(label_style)
        self.date_label.move(155, 200)
        self.date_edit = QDateEdit(self.central_widget)
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setDisplayFormat("dd/MM/yyyy")
        self.date_edit.setGeometry(290, 200, 150, 25)
        self.date_edit.setCalendarPopup(False)
        self.date_edit.setReadOnly(True)
        self.date_edit.setButtonSymbols(QDateEdit.ButtonSymbols.NoButtons)

        # Time (auto-updating, synced with system)
        self.time_label = QLabel("Time:", self.central_widget)
        self.time_label.setStyleSheet(label_style)
        self.time_label.move(155, 253)
        self.time_now = QTimeEdit(self.central_widget)
        self.time_now.setDisplayFormat("hh:mm AP")  # 12-hour format
        self.time_now.setGeometry(290, 250, 150, 25)
        self.time_now.setReadOnly(True)
        self.time_now.setButtonSymbols(QTimeEdit.ButtonSymbols.NoButtons)

        # --- Timer for updating datetime ---
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_datetime)
        self.timer.start(1000)  # update every second
        self.update_datetime()

        # --- Buttons ---
        self.add_button = QPushButton("Add Attendance", self.central_widget)
        self.add_button.setStyleSheet(self.stylesheet.add_button)
        self.add_button.setGeometry(250, 380, 120, 40)
        self.add_button.clicked.connect(self.add_attendance.add_att)

        self.refresh_button = QPushButton("Refresh", self.central_widget)
        self.refresh_button.setStyleSheet(self.stylesheet.refresh)
        self.refresh_button.setGeometry(1010, 90, 60, 30)
        self.refresh_button.clicked.connect(self.load_att.load_att)

        self.search_label = QLabel("Search Attendance", self.central_widget)
        self.search_label.setStyleSheet("font-size: 10pt; font-family: 'Arial'; font-weight: Bold; color: white;")
        self.search_label.move(450, 103)

        self.search_field = QLineEdit(self.central_widget)
        self.search_field.setPlaceholderText("Input ID/NAME")
        self.search_field.setStyleSheet(
            "font-size: 10pt; font-family: 'Arial'; border: 1px solid #555; background-color: white; color: black;"
        )
        self.search_field.setGeometry(575, 100, 120, 20)
        self.search_button = QPushButton("🔍", self.central_widget)
        self.search_button.setStyleSheet(self.stylesheet.search_button)
        self.search_button.setGeometry(697, 100, 20, 20)
        self.search_button.clicked.connect(lambda: self.load_att.load_att(self.search_field.text()))

        # --- Load Attendance Data ---
        self.load_att.load_att()

    # --- METHODS ---
    def update_datetime(self):
        """Sync both time and date with system clock every second"""
        current_time = QTime.currentTime()
        self.time_now.setTime(current_time)
        self.date_edit.setDate(QDate.currentDate())

    def clear_inputs(self):
        self.search_field.clear()
        self.name_field.clear()
        self.date_edit.setDate(QDate.currentDate())


    def switch_page(self, window_class):
        self.new_window = window_class()
        self.new_window.show()
        self.close()
