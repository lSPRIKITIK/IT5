from PyQt6.QtCore import QDate, QTime, QDateTime
from PyQt6.QtWidgets import QMessageBox

class att_add:
    def __init__(self, main):
        self.m = main

    def add_att(self):
        try:
            name = self.m.name_field.text().strip()
            if not name:
                self.m.QMessageBox.warning(self.m, "Input Error", "Please enter employee name.")
                return
            emp = self.m.db.c.execute(
                "SELECT id, name FROM Employee WHERE name=?", (name,)
            ).fetchone()
            if not emp:
                self.m.QMessageBox.warning(self.m, "Not Found", f"Employee '{name}' not found in database.")
                self.m.clear_inputs()
                return
            emp_id = emp[0]
            today = QDate.currentDate().toString("dd/MM/yyyy")
            current_time = QTime.currentTime()
            current_time_str = current_time.toString("hh:mm AP")
            parsed_time = QTime.fromString(current_time_str, "hh:mm AP")
            if not parsed_time.isValid():
                parsed_time = current_time
            current_dt = QDateTime(QDate.currentDate(), parsed_time)
            records = self.m.db.c.execute(
                "SELECT id, log, time FROM Attendance WHERE emp_id=? AND date=? ORDER BY id",
                (emp_id, today)
            ).fetchall()

            in_logged = any(r[1] == "IN" for r in records)
            out_logged = any(r[1] == "OUT" for r in records)
            break_count = sum(1 for r in records if r[1] == "BREAK")
            on_break = records and records[-1][1] == "BREAK"
            if out_logged:
                self.m.QMessageBox.information(self.m, "Info", f"{name} already logged OUT today.")
                self.m.clear_inputs()
                return
            if not in_logged:
                with self.m.db.conn:
                    self.m.db.c.execute(
                        "INSERT INTO Attendance (emp_id, name, date, time, log) VALUES (?, ?, ?, ?, ?)",
                        (emp_id, name, today, current_time_str, "IN"))
                self.m.QMessageBox.information(self.m, "Success", f"{name} logged IN at {current_time_str}")
            elif on_break:
                break_start_str = records[-1][2]
                break_start_time = QTime.fromString(break_start_str, "hh:mm AP")
                if not break_start_time.isValid():
                    break_start_time = current_time
                break_start_dt = QDateTime(QDate.currentDate(), break_start_time)
                if break_start_dt > current_dt:
                    current_dt = current_dt.addDays(1)
                elapsed_mins = break_start_dt.secsTo(current_dt) // 60
                if elapsed_mins > 30:
                    log_type = "EXCEEDED BREAK"
                    self.m.QMessageBox.warning(
                        self.m, "Break Exceeded", f"{name} returned late from break ({elapsed_mins} mins). Marked as EXCEEDED BREAK.")
                else:
                    log_type = "RETURNED"
                with self.m.db.conn:
                    self.m.db.c.execute(
                        "INSERT INTO Attendance (emp_id, name, date, time, log) VALUES (?, ?, ?, ?, ?)",
                        (emp_id, name, today, current_time_str, log_type))
                self.m.QMessageBox.information(self.m, "Returned", f"{name} returned from break at {current_time_str}")
            elif break_count < 2:
                msg = QMessageBox(self.m)
                msg.setWindowTitle("Attendance Option")
                msg.setText(f"Do you want to take a break ({2-break_count} breaks remaining), or log out?")
                take_break = msg.addButton("Take Break", QMessageBox.ButtonRole.AcceptRole)
                log_out = msg.addButton("Log Out", QMessageBox.ButtonRole.DestructiveRole)
                msg.exec()
                clicked = msg.clickedButton()
                if clicked == take_break:
                    with self.m.db.conn:
                        self.m.db.c.execute(
                            "INSERT INTO Attendance (emp_id, name, date, time, log) VALUES (?, ?, ?, ?, ?)",
                            (emp_id, name, today, current_time_str, "BREAK")
                        )
                    self.m.QMessageBox.information(self.m, "Break", f"{name} started a break at {current_time_str}")
                elif clicked == log_out:
                    with self.m.db.conn:
                        self.m.db.c.execute(
                            "INSERT INTO Attendance (emp_id, name, date, time, log) VALUES (?, ?, ?, ?, ?)",
                            (emp_id, name, today, current_time_str, "OUT")
                        )
                    self.m.QMessageBox.information(self.m, "Success", f"{name} logged OUT at {current_time_str}")
                else:
                    self.m.clear_inputs()
                    return
            else:
                with self.m.db.conn:
                    self.m.db.c.execute(
                        "INSERT INTO Attendance (emp_id, name, date, time, log) VALUES (?, ?, ?, ?, ?)",
                        (emp_id, name, today, current_time_str, "OUT")
                    )
                self.m.QMessageBox.information(self.m, "Success", f"{name} logged OUT at {current_time_str}")
            self.m.clear_inputs()
            self.m.load_att.load_att()
        except Exception as e:
            import traceback
            print("Add Attendance Error:", e)
            traceback.print_exc()
            self.m.QMessageBox.critical(self.m, "Error", f"Failed to add attendance:\n{e}")
