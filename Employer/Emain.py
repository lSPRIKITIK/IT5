import sys
from PyQt6.QtGui import QPalette, QColor
from PyQt6.QtWidgets import QApplication
from EmployerGUI import employer_window

def main():
    app = QApplication(sys.argv)
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor("#dadada"))
    app.setPalette(palette)

    window = employer_window()
    window.setAutoFillBackground(True)
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
