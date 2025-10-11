class pay_calc:
    def __init__(self, main):
        self.m = main

    def calculate_payroll(self):
        hourly_rate_text = self.m.salary_field.text().strip()
        if not hourly_rate_text:
            self.m.QMessageBox.warning(self, "Input Error", "Please enter hourly rate.")
            return

        try:
            hourly_rate = float(hourly_rate_text)
        except ValueError:
            self.m.QMessageBox.warning(self, "Input Error", "Invalid hourly rate.")
            return

        self.m.payroll_table.setRowCount(0)

        employees = self.m.db.fetch_all_employees()
        if not employees:
            self.m.QMessageBox.information(self, "Info", "No employees found.")
            return

        from datetime import datetime

        for emp in employees:
            emp_id, name = emp[0], emp[1]
            attendance_records = self.m.db.fetch_attendance_by_emp_id(emp_id)
            total_seconds = 0
            in_dt = None
            break_start_dt = None
            for row in attendance_records:
                date_str = row[3]
                time_str = row[4]
                log_type = (row[5] or "").upper().strip()
                try:
                    rec_dt = datetime.strptime(f"{date_str} {time_str}", "%d/%m/%Y %I:%M %p")
                except Exception:
                    continue
                if log_type == "IN":
                    in_dt = rec_dt
                elif log_type == "BREAK" and in_dt is not None:
                    break_start_dt = rec_dt
                elif log_type in ("RETURNED", "EXCEEDED BREAK") and break_start_dt is not None:
                    elapsed_break_mins = int((rec_dt - break_start_dt).total_seconds() // 60)
                    if elapsed_break_mins > 30:
                        excess_seconds = (elapsed_break_mins - 30) * 60
                        total_seconds -= excess_seconds

                    break_start_dt = None
                elif log_type == "OUT" and in_dt is not None:

                    worked = (rec_dt - in_dt).total_seconds()
                    if worked > 0:
                        total_seconds += worked
                    in_dt = None
                    break_start_dt = None

            total_seconds = max(total_seconds, 0)
            total_hours = total_seconds / 3600.0
            pay_amount = total_hours * hourly_rate

            row_idx = self.m.payroll_table.rowCount()
            self.m.payroll_table.insertRow(row_idx)
            self.m.payroll_table.setItem(row_idx, 0, self.m.QTableWidgetItem(str(emp_id)))
            self.m.payroll_table.setItem(row_idx, 1, self.m.QTableWidgetItem(name))
            self.m.payroll_table.setItem(row_idx, 2, self.m.QTableWidgetItem(f"{pay_amount:.2f}"))
            self.m.payroll_table.setItem(row_idx, 3, self.m.QTableWidgetItem(f"{total_hours:.2f} hrs"))

        self.m.QMessageBox.information(self.m, "Payroll Calculated", "Payroll calculation completed successfully.")

