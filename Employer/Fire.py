
class emp_fire:
    def __init__(self, main):
        self.m = main

    def fire_emp(self):
        selected_rows = self.m.table.selectedItems()
        if not selected_rows:
            self.m.QMessageBox.warning(self.m, "No selected", "Please select an employee from the table")
            return
        row = selected_rows[0].row()
        emp_id = self.m.table.item(row, 0)
        emp_name = self.m.table.item(row, 1)
        if emp_id is None or emp_name is None:
            self.m.QMessageBox.critical(self.m, "Data Error", "Could not read employee data from the selected row.")
            return
        emp_id = int(emp_id.text())
        emp_name = emp_name.text()
        confirmation = self.m.QMessageBox.question(self.m, "Confirm Fire Employee",
                                            f"Are you sure you want to fire {emp_name} (ID: {emp_id})?",
                                            self.m.QMessageBox.StandardButton.Yes | self.m.QMessageBox.StandardButton.No)
        if confirmation == self.m.QMessageBox.StandardButton.Yes:
            try:
                self.m.db.delete(emp_id)
                self.m.load_table_data.load_table()
                self.m.clear.clearer()
                self.m.QMessageBox.information(self.m, "Success", f"Employee {emp_name} has been fired!")
            except Exception as e:
                self.m.QMessageBox.critical(self.m, "Database Error", f"Failed to fire employee: {e}")