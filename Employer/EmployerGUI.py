import datetime
from PyQt6.QtCore import Qt, QDate, QTime, QDateTime
from PyQt6.QtWidgets import (QWidget, QMainWindow, QPushButton, QComboBox, QLabel, QLineEdit,
                             QTableWidget, QHeaderView, QMessageBox, QTableWidgetItem, QDateEdit)
from PyQt6.QtGui import QIcon
from Database import database
from SheetStyle import stylesheet
from Search import emp_search
from Add import emp_add
from Clearer import clear
from Fire import emp_fire
from Load_table import load_table_data
from Attendance.AttendanceGUI import attendance_window
from calculate_pay import pay_calc



def _set_combo_box_value(combo_box, text):
    index = combo_box.findText(text)
    combo_box.setCurrentIndex(index)

class employer_window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.stylesheet = stylesheet
        self.db = database()
        self.x = datetime.datetime.now()
        self.day = self.x.day
        self.month = self.x.month
        self.year = self.x.year

        self.QMessageBox = QMessageBox
        self.QTableWidgetItem = QTableWidgetItem
        self.Qt = Qt
        self.emp_search = emp_search(self)
        self.emp_add = emp_add(self)
        self.clear = clear(self)
        self.emp_fire = emp_fire(self)
        self.load_table_data = load_table_data(self)
        self.pay_calc = pay_calc(self)

        self.editing_id: int | None = None
        self.pay_checker = False
        self.work_checker = False
        self.gender_checker = False
        self.label_size = "font-size: 12pt; color: black; font-weight: bold"
        self.input_field = "font-size: 10pt; font-family: 'Arial'; border: 1px solid #555; "
        self.app_icon = QIcon("../UMLOGO.png")
        self.setWindowTitle("payroll GUI - Employer Page")
        self.setFixedSize(1100, 800)
        self.setWindowIcon(self.app_icon)
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)


        self.pages = QWidget(self.central_widget)
        self.pages.setStyleSheet(self.stylesheet.pages_background)
        self.pages.setGeometry(-10, 0, 140, 800)

        self.employer_page = QPushButton("Employer Page", self.central_widget)
        self.employer_page.setStyleSheet(self.stylesheet.on_page)
        self.employer_page.setGeometry(3, 15, 140 , 30)

        self.attendance_page = QPushButton("Attendance Page", self.central_widget)
        self.attendance_page.setStyleSheet(self.stylesheet.not_on_page)
        self.attendance_page.setGeometry(3, 50, 120, 30)
        self.attendance_page.clicked.connect(self.open_attendance_page)


        self.input_background =  QWidget(self.central_widget)
        self.input_background.setStyleSheet(self.stylesheet.input_background)
        self.input_background.setGeometry(150, 120, 295, 650)

        self.emp_background = QWidget(self.central_widget)
        self.emp_background.setStyleSheet(self.stylesheet.emp_background)
        self.emp_background.setGeometry(450, 90, 630, 40)

        self.emp_label = QLabel("EMPLOYEES DATA", self.central_widget)
        self.emp_label.setStyleSheet("font-size: 15pt; font-family: 'Arial'; color: white;")
        self.emp_label.move(730, 100)

        self.header = ["ID", "Name", "Gender", "Date Started", "Work Position"]
        self.table = QTableWidget(self.central_widget)
        self.table.setColumnCount(len(self.header))
        self.table.cellDoubleClicked.connect(self.on_cell_double_clicked)
        self.header_view = self.table.horizontalHeader()
        self.table.verticalHeader().setVisible(False)
        self.table.setStyleSheet(self.stylesheet.table)
        self.header_view.setStyleSheet("font-weight: bold; color: black; background-color: #E0E0E0; ")
        self.header_view.setSectionsMovable(False)
        for i in range(len(self.header)):
            self.header_view.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)
        self.table.setHorizontalHeaderLabels(self.header)
        self.table.setGeometry(450, 120, 630, 430)
        self.load_table_data.load_table()

        self.name_label = QLabel("Name:", self.central_widget)
        self.name_label.setStyleSheet(self.label_size)
        self.name_label.move(155, 150)
        self.name_field = QLineEdit(self.central_widget)
        self.name_field.setStyleSheet(self.input_field)
        self.name_field.setPlaceholderText("Name")
        self.name_field.setGeometry(290, 151, 150, 25)

        self.gender_label = QLabel("Gender:", self.central_widget)
        self.gender_label.setStyleSheet(self.label_size)
        self.gender_label.move(155, 200)
        self.gender = ["--- Select Gender ---", "Male", "Female"]
        self.gender_combo = QComboBox(self.central_widget)
        self.gender_combo.addItems(self.gender)
        self.gender_combo.setGeometry(290, 201, 150, 25)
        self.gender_combo.activated.connect(self.handle_gender_selection)

        self.start_label = QLabel("Date Started: ", self.central_widget)
        self.start_label.setStyleSheet(self.label_size)
        self.start_label.move(155, 250)
        self.initial_date = QDate(self.year, self.day, self.month)
        self.date_edit = QDateEdit(self.central_widget)
        self.date_edit.setDate(self.initial_date)
        self.date_edit.setDisplayFormat("dd/MM/yyyy")
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setGeometry(290, 251, 150, 25)

        self.work_label = QLabel("Work Position:", self.central_widget)
        self.work_label.setStyleSheet(self.label_size)
        self.work_label.move(155, 301)
        self.work_position = ["--- Select Position ---", "Associate", "Technician", "Analyst",
                              "Specialist", "I.T Specialist", "Manager", "Director"]
        self.work_combo = QComboBox(self.central_widget)
        self.work_combo.addItems(self.work_position)
        self.work_combo.setGeometry(290, 301, 150, 25)
        self.work_combo.activated.connect(self.handle_work_selection)

        self.add_button = QPushButton("Add Employee", self.central_widget)
        self.add_button.setStyleSheet(self.stylesheet.add_button)
        self.add_button.setGeometry(165, 350, 120, 40)
        self.add_button.clicked.connect(self.emp_add.add_emp)

        self.fire_button = QPushButton("Fire Employee", self.central_widget)
        self.fire_button.setStyleSheet(self.stylesheet.fire_button)
        self.fire_button.setGeometry(320, 350, 120, 40)
        self.fire_button.clicked.connect(self.emp_fire.fire_emp)

        # ----------------- Payroll Panel -----------------
        self.payroll_label = QLabel("Payroll System", self.central_widget)
        self.payroll_label.setStyleSheet("font-size: 15pt; font-family: 'Arial'; color: black;")
        self.payroll_label.move(235, 100)

        self.salary_label = QLabel("Hourly Rate:", self.central_widget)
        self.salary_label.setStyleSheet(self.label_size)
        self.salary_label.move(155, 490)
        self.salary_field = QLineEdit(self.central_widget)
        self.salary_field.setStyleSheet(self.input_field)
        self.salary_field.setGeometry(320, 490, 120, 25)

        self.calculate_payroll_btn = QPushButton("Calculate Payroll", self.central_widget)
        self.calculate_payroll_btn.setStyleSheet(self.stylesheet.add_button)
        self.calculate_payroll_btn.setGeometry(230, 550, 150, 40)
        self.calculate_payroll_btn.clicked.connect(self.pay_calc.calculate_payroll)

        self.payroll_table = QTableWidget(self.central_widget)
        self.payroll_table.setColumnCount(4)
        self.payroll_table.setHorizontalHeaderLabels(["ID", "Name", "Pay Amount", "Hours Worked"])
        self.payroll_table.setGeometry(450, 560, 630, 200)
        self.payroll_table.verticalHeader().setVisible(False)
        header_view = self.payroll_table.horizontalHeader()
        for i in range(4):
            header_view.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)
        self.payroll_table.setStyleSheet(self.stylesheet.table)

        self._search = QLabel("Search Employee", self.central_widget)
        self._search.setStyleSheet("font-size: 10pt; font-family: 'Arial'; font-weight: Bold; color: white;")
        self._search.move(450, 103)
        self.search_field = QLineEdit(self.central_widget)
        self.search_field.setPlaceholderText("Input ID/NAME")
        self.search_field.setStyleSheet("font-size: 10pt; font-family: 'Arial'; "
                                        "border: 1px solid #555; background-color: white; color: black;")
        self.search_field.setGeometry(565, 100, 120, 20)
        self.search_button = QPushButton("🔍", self.central_widget)
        self.search_button.setStyleSheet(self.stylesheet.search_button)
        self.search_button.setGeometry(687, 100, 20, 20)
        self.search_button.clicked.connect(self.emp_search.search_emp)

        self.refresh_btn = QPushButton("Refresh", self.central_widget)
        self.refresh_btn.setStyleSheet(self.stylesheet.refresh)
        self.refresh_btn.setGeometry(1010, 90, 60, 30)
        self.refresh_btn.clicked.connect(self.refresh)

    def open_attendance_page(self):
        self.new_window = attendance_window()
        self.new_window.show()
        self.close()

    def handle_gender_selection(self, index):
        if not self.gender_checker and index > 0:
            self.gender_combo.removeItem(0)
            self.gender_checker = True

    def handle_work_selection(self, index):
        if not self.work_checker and index > 0:
            self.work_combo.removeItem(0)
            self.work_checker = True

    def refresh(self):
        self.load_table_data.load_table()
        self.clear.clearer()


    def on_cell_double_clicked(self, row):
        self.editing_id = int(self.table.item(row, 0).text())
        self.add_button.setText("Update Employee")
        name = self.table.item(row, 1).text()
        gender = self.table.item(row, 2).text()
        date_started_str = self.table.item(row, 3).text()
        date_format = "dd/MM/yyyy"
        date_to_load = QDate.fromString(date_started_str, date_format)
        pay_type = self.table.item(row, 4).text()
        work_position = self.table.item(row, 4).text()
        self.name_field.setText(name)
        self.date_edit.setDate(date_to_load)
        _set_combo_box_value(self.gender_combo, gender)
        _set_combo_box_value(self.work_combo, work_position)