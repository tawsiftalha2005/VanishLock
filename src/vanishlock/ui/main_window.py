from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QFrame,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QWidget,
)

from vanishlock.core.engine import ProtectionEngine


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.engine = ProtectionEngine()

        self.setWindowTitle("VanishLock")
        self.setMinimumSize(900, 600)
        self.resize(1100, 700)

        self._setup_ui()
        self._load_settings()
        self._update_status()

    def _setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(40, 35, 40, 35)
        main_layout.setSpacing(22)

        header = QLabel("VANISHLOCK")
        header.setStyleSheet(
            "font-size: 25px; font-weight: 800; letter-spacing: 3px;"
        )

        # Protection status
        status_card = QFrame()
        status_card.setObjectName("card")
        status_layout = QVBoxLayout(status_card)
        status_layout.setContentsMargins(28, 24, 28, 24)

        status_title = QLabel("PROTECTION STATUS")
        status_title.setStyleSheet(
            "color: #999999; font-size: 11px; font-weight: 700;"
        )

        self.status_value = QLabel()
        self.status_value.setStyleSheet(
            "font-size: 23px; font-weight: 600;"
        )

        self.status_description = QLabel()
        self.status_description.setWordWrap(True)
        self.status_description.setStyleSheet(
            "color: #999999; font-size: 13px;"
        )

        status_layout.addWidget(status_title)
        status_layout.addWidget(self.status_value)
        status_layout.addWidget(self.status_description)

        # Protection controls
        controls_card = QFrame()
        controls_card.setObjectName("card")
        controls_layout = QVBoxLayout(controls_card)
        controls_layout.setContentsMargins(28, 24, 28, 24)
        controls_layout.setSpacing(16)

        controls_title = QLabel("SECURITY TRIGGERS")
        controls_title.setStyleSheet(
            "font-size: 13px; font-weight: 700; letter-spacing: 1px;"
        )

        self.walk_away_checkbox = QCheckBox(
            "Lock when I get up or leave my computer"
        )
        self.fist_checkbox = QCheckBox(
            "Lock when I make a fist with my right hand"
        )

        self.walk_away_checkbox.stateChanged.connect(
            lambda state: self._update_trigger(
                "walk_away_enabled", state
            )
        )
        self.fist_checkbox.stateChanged.connect(
            lambda state: self._update_trigger(
                "right_hand_fist_enabled", state
            )
        )

        controls_layout.addWidget(controls_title)
        controls_layout.addWidget(self.walk_away_checkbox)
        controls_layout.addWidget(self.fist_checkbox)

        # Start and Stop buttons
        button_layout = QHBoxLayout()

        self.start_button = QPushButton("START PROTECTION")
        self.stop_button = QPushButton("STOP PROTECTION")

        self.start_button.clicked.connect(self._start_protection)
        self.stop_button.clicked.connect(self._stop_protection)

        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)

        main_layout.addWidget(header)
        main_layout.addWidget(status_card)
        main_layout.addWidget(controls_card)
        main_layout.addLayout(button_layout)
        main_layout.addStretch()

        self.setStyleSheet("""
            QMainWindow {
                background-color: #101010;
            }

            QWidget {
                color: #FFFFFF;
                font-family: "SF Pro Display", "Arial";
                font-size: 14px;
            }

            QFrame#card {
                background-color: #1B1B1B;
                border: 1px solid #353535;
                border-radius: 16px;
            }

            QCheckBox {
                spacing: 12px;
                padding: 8px;
            }

            QCheckBox::indicator {
                width: 19px;
                height: 19px;
            }

            QPushButton {
                background-color: #FFFFFF;
                color: #111111;
                border: none;
                border-radius: 10px;
                padding: 15px;
                font-weight: 700;
            }

            QPushButton:hover {
                background-color: #DDDDDD;
            }

            QPushButton:disabled {
                background-color: #444444;
                color: #888888;
            }
        """)

    def _load_settings(self):
        settings = self.engine.settings

        self.walk_away_checkbox.blockSignals(True)
        self.fist_checkbox.blockSignals(True)

        self.walk_away_checkbox.setChecked(
            settings.get("walk_away_enabled")
        )
        self.fist_checkbox.setChecked(
            settings.get("right_hand_fist_enabled")
        )

        self.walk_away_checkbox.blockSignals(False)
        self.fist_checkbox.blockSignals(False)

    def _update_trigger(self, trigger, state):
        self.engine.update_trigger(trigger, state == Qt.CheckState.Checked.value)

    def _start_protection(self):
        self.engine.start()
        self._update_status()

    def _stop_protection(self):
        self.engine.stop()
        self._update_status()

    def _update_status(self):
        running = self.engine.is_running

        if running:
            self.status_value.setText("Protection is currently ON")
            self.status_description.setText(
                "Protection has been enabled. Detection monitoring "
                "will be connected in the next step."
            )
        else:
            self.status_value.setText("Protection is currently OFF")
            self.status_description.setText(
                "Configure your security triggers to protect your computer."
            )

        self.start_button.setEnabled(not running)
        self.stop_button.setEnabled(running)
