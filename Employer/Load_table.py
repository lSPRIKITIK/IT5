
class load_table_data:
    def __init__(self, main):
        self.m = main

    def load_table(self, employees=None):
        self.m.table.setRowCount(0)
        try:
            if employees is None:
                all_employees = self.m.db.fetch_all()
            else:
                all_employees = employees
            row_count = len(all_employees)
            self.m.table.setRowCount(row_count)
            for row, record in enumerate(all_employees):
                id_item = self.m.QTableWidgetItem(str(record[0]))
                id_item.setFlags(self.m.Qt.ItemFlag.ItemIsEnabled | self.m.Qt.ItemFlag.ItemIsSelectable)
                id_item.setTextAlignment(self.m.Qt.AlignmentFlag.AlignCenter)
                self.m.table.setItem(row, 0, id_item)
                self.m.table.setItem(row, 1, self.m.QTableWidgetItem(record[1]))
                self.m.table.setItem(row, 2, self.m.QTableWidgetItem(record[2]))
                self.m.table.setItem(row, 3, self.m.QTableWidgetItem(record[3]))
                self.m.table.setItem(row, 4, self.m.QTableWidgetItem(record[4]))
        except Exception as e:
            self.m.QMessageBox.critical(self.m, "Data Error", f"Failed to load table data: {e}")