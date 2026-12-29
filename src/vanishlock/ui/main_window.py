
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("VanishLock")
        self.setMinimumSize(900, 600)
        self.resize(1100, 700)

        self._setup_ui()

    def _setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(40, 35, 40, 35)
        main_layout.setSpacing(24)

        # Header
        header = QLabel("VANISHLOCK")
        header.setStyleSheet("""
            color: #FFFFFF;
            font-size: 25px;
            font-weight: 800;
            letter-spacing: 3px;
        """)

        # Protection status card
        status_card = QFrame()
        status_card.setObjectName("statusCard")

        status_layout = QVBoxLayout(status_card)
        status_layout.setContentsMargins(28, 25, 28, 25)
        status_layout.setSpacing(12)

        status_title = QLabel("PROTECTION STATUS")
        status_title.setStyleSheet("""
            color: #999999;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 2px;
        """)

        status_value = QLabel("Protection is currently OFF")
        status_value.setStyleSheet("""
            color: #FFFFFF;
            font-size: 23px;
            font-weight: 600;
        """)

        status_description = QLabel(
            "Configure your security triggers to protect your computer."
        )
        status_description.setWordWrap(True)
        status_description.setStyleSheet("""
            color: #888888;
            font-size: 13px;
        """)

        status_layout.addWidget(status_title)
        status_layout.addWidget(status_value)
        status_layout.addWidget(status_description)

        # Main layout
        main_layout.addWidget(header)
        main_layout.addWidget(status_card)
        main_layout.addStretch()

        # Application styling
        self.setStyleSheet("""
            QMainWindow {
                background-color: #101010;
            }

            QWidget {
                color: #FFFFFF;
                font-family: "SF Pro Display", "Arial";
            }

            QFrame#statusCard {
                background-color: #1B1B1B;
                border: 1px solid #353535;
                border-radius: 16px;
            }
        """)
