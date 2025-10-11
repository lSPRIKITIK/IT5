

class emp_add:
    def __init__(self, main):
        self.m = main

    def add_emp(self):
        name = self.m.name_field.text()
        date = self.m.date_edit.date()
        start_date = date.toString("dd/MM/yyyy")
        work_position = self.m.work_combo.currentText()
        gender = self.m.gender_combo.currentText()
        if not name:
            self.m.QMessageBox.warning(self.m, "Invalid Input", "Name should not be empty.")
            return
        elif gender.startswith("---"):
            self.m.QMessageBox.warning(self.m, "Input Error", "Please select Gender.")
            return
        elif work_position.startswith("---"):
            self.m.QMessageBox.warning(self.m, "Input Error", "Please select a Work Position.")
            return
        if self.m.editing_id:
            try:
                self.m.db.update(
                    self.m.editing_id,
                    name,
                    gender,
                    start_date,
                    work_position
                )
                self.m.load_table_data.load_table()
                self.m.QMessageBox.information(self.m, "Success",
                                        f"Employee {name} (ID: {self.m.editing_id}) updated successfully.")
            except Exception as e:
                self.m.QMessageBox.critical(self.m, "Database Error", f"Failed to update employee: {e}")
        else:
            try:
                self.m.db.add(name, gender, start_date, work_position)
                self.m.load_table_data.load_table()
                self.m.QMessageBox.information(self.m, "Success", f"Employee {name} added successfully.")
            except Exception as e:
                self.m.QMessageBox.critical(self.m, "Database Error", f"Failed to add employee: {e}")
        self.m.clear.clearer()
