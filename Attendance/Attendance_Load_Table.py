from PyQt6.QtWidgets import QTableWidgetItem, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

class att_load:
    def __init__(self, main):
        self.m = main

    def load_att(self, search_term=None):
        try:
            self.m.table.setRowCount(0)
            if search_term and search_term.strip():
                all_records = self.m.db.search_attendance(search_term.strip())
            else:
                all_records = self.m.db.fetch_attendance()

            if not all_records:
                if search_term:
                    self.m.QMessageBox.information(self.m, "Search", f"No records found for '{search_term}'.")
                return

            for row_index, record in enumerate(all_records):
                self.m.table.insertRow(row_index)
                for col_index, value in enumerate(record):
                    item = QTableWidgetItem(str(value))
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    if col_index == 4:
                        log_value = str(value).upper()
                        if log_value == "IN":
                            item.setBackground(QColor("#4CAF50"))
                        elif log_value == "BREAK":
                            item.setBackground(QColor("#FF9800"))
                        elif log_value == "RETURNED":
                            item.setBackground(QColor("#FFC107"))
                        elif log_value == "OUT":
                            item.setBackground(QColor("#FFEB3B"))
                        elif log_value == "EXCEEDED BREAK":
                            item.setBackground(QColor("#F44336"))
                    self.m.table.setItem(row_index, col_index, item)

            self.m.table.resizeRowsToContents()
        except Exception as e:
            self.m.QMessageBox.critical(self.m, "Error", f"Failed to load attendance:\n{e}")
        finally:
            self.m.clear_inputs()
