
class clear:
    def __init__(self, main):
        self.m = main

    def clearer(self):
        self.m.editing_id = None
        self.m.add_button.setText("Add Employee")
        self.m.name_field.clear()
        self.m.search_field.clear()
        if self.m.gender_checker:
            if self.m.gender_combo.itemText(0) != "---Select Gender ---":
                self.m.gender_combo.insertItem(0, "---Select Gender ---")
            self.m.gender_checker = False
            if self.m.work_combo.itemText(0) != "---Select Work Position ---":
                self.m.work_combo.insertItem(0, "---Select Work Position ---")
            self.m.work_checker = False
        self.m.gender_combo.setCurrentIndex(0)
        self.m.date_edit.setDate(self.m.initial_date)
        self.m.work_combo.setCurrentIndex(0)

