
class emp_search:
    def __init__(self, main):
        self.m = main

    def search_emp(self):
        search_term = self.m.search_field.text().strip()
        if not search_term:
            self.m.QMessageBox.warning(self.m, "Empty search.", "Please input name/ID to search")
            return
        search_results = self.m.db.search_db(search_term)

        if not search_results:
            self.m.QMessageBox.information(self.m, "Search Result", f"No employee found matching '{search_term}'.")
            self.m.load_table_data.load_table()
        else:
            self.m.load_table_data.load_table(search_results)
        self.m.search_field.clear()