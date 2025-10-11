import sqlite3

class database:
    def __init__(self, db_name="employees.db"):
        self.conn = sqlite3.connect(db_name)
        self.c = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Employee(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            gender TEXT NOT NULL,
            date_started TEXT NOT NULL,
            position TEXT NOT NULL
        )""")

        self.c.execute("""
        CREATE TABLE IF NOT EXISTS Attendance(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT,
            log TEXT NOT NULL,
            FOREIGN KEY(emp_id) REFERENCES Employee(id)
        )""")

        self.c.execute("""
        CREATE TABLE IF NOT EXISTS payroll(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            pay_period TEXT NOT NULL,
            gross_pay REAL NOT NULL,
            deductions REAL NOT NULL,
            net_pay REAL NOT NULL
        )
        """)

        self.conn.commit()

    def fetch_all(self):
        self.c.execute("SELECT * FROM Employee")
        return self.c.fetchall()

    def add(self, name, gender, date_started, position):
        with self.conn:
            self.c.execute("""
                INSERT INTO Employee (name, gender, date_started, position) 
                VALUES (?, ?, ?, ?)""",
                (name, gender, date_started, position))

    def delete(self, emp_id):
        with self.conn:
            self.c.execute("DELETE FROM Employee WHERE id=?", (emp_id,))

    def find(self, _id: int):
        row = self.c.execute("SELECT * FROM Employee WHERE id=?", (_id,)).fetchone()
        return row if row else None

    def update(self, emp_id, name, gender, date_started, position):
        with self.conn:
            self.c.execute("""
                UPDATE Employee 
                SET 
                    name = ?, 
                    gender = ?, 
                    date_started = ?,  
                    position = ?
                WHERE id = ?""",
                (name, gender, date_started, position, emp_id))

    def search_db(self, search_term):
        try:
            search_id = int(search_term)
            self.c.execute("SELECT * FROM Employee WHERE id = ?", (search_id,))
            results = self.c.fetchall()
            if results:
                return results
        except ValueError:
            pass
        search_pattern = f'%{search_term}%'
        self.c.execute("SELECT * FROM Employee WHERE name LIKE ?", (search_pattern,))
        return self.c.fetchall()

    def fetch_attendance(self):
        self.c.execute("SELECT emp_id, name, date, time, log FROM Attendance")
        return self.c.fetchall()

    def search_attendance(self, search_term):
        search_pattern = f'%{search_term}%'
        try:
            emp_id = int(search_term)
        except ValueError:
            emp_id = -1
        self.c.execute("""
            SELECT emp_id, name, date, time, log
            FROM Attendance
            WHERE name LIKE ? OR emp_id = ?
        """, (search_pattern, emp_id))
        return self.c.fetchall()

    def fetch_today_logs(self, emp_id, date_str):
        self.c.execute("""
            SELECT log FROM Attendance
            WHERE emp_id = ? AND date = ?
        """, (emp_id, date_str))
        return [row[0] for row in self.c.fetchall()]

    def add_attendance(self, emp_id, name, date_str, time_str, log_type):
        with self.conn:
            self.c.execute("""
                INSERT INTO Attendance (emp_id, name, date, time, log)
                VALUES (?, ?, ?, ?, ?)""",
                (emp_id, name, date_str, time_str, log_type))

    def add_payroll(self, emp_id, name, pay_period, gross, deductions, net):
        with self.conn:
            self.c.execute("""
                INSERT INTO payroll (emp_id, name, pay_period, gross_pay, deductions, net_pay)
                VALUES (?, ?, ?, ?, ?, ?)""",
                (emp_id, name, pay_period, gross, deductions, net))

    def fetch_payroll(self):
        self.c.execute("""
            SELECT emp_id, name, pay_period, gross_pay, deductions, net_pay
            FROM payroll
        """)
        return self.c.fetchall()

    def search_payroll(self, search_term):
        search_pattern = f'%{search_term}%'
        try:
            emp_id = int(search_term)
        except ValueError:
            emp_id = -1
        self.c.execute("""
            SELECT emp_id, name, pay_period, gross_pay, deductions, net_pay
            FROM payroll
            WHERE name LIKE ? OR emp_id = ?
        """, (search_pattern, emp_id))
        return self.c.fetchall()

    def close(self):
        self.conn.close()

    def fetch_all_employees(self):
        self.c.execute("SELECT id, name FROM Employee")
        return self.c.fetchall()

    def fetch_attendance_by_emp_id(self, emp_id):
        self.c.execute(
            "SELECT id, emp_id, name, date, time, log FROM Attendance WHERE emp_id = ?",
            (emp_id,)
        )
        rows = self.c.fetchall()

        from datetime import datetime
        def _parse_row_dt(r):
            try:
                return datetime.strptime(f"{r[3]} {r[4]}", "%d/%m/%Y %I:%M %p")
            except Exception:
                return datetime.min
        rows.sort(key=_parse_row_dt)
        return rows

