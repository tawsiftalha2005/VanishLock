
import sys

from PySide6.QtWidgets import QApplication

from vanishlock.ui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("VanishLock")
    app.setOrganizationName("VanishLock")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
