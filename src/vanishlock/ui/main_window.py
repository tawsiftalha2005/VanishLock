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
            "font-size: 25px; font-weight: 800; letter-spacing: 3px; color: #FFFFFF;"
        )
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)

        status_card = QFrame()
        status_card.setObjectName("statusCard")
        status_layout = QVBoxLayout(status_card)
        status_layout.setContentsMargins(28, 24, 28, 24)

        status_title = QLabel("PROTECTION STATUS")
        status_title.setStyleSheet(
            "color: #A99BCF; font-size: 11px; font-weight: 700; letter-spacing: 1.5px;"
        )

        self.status_value = QLabel()
        self.status_value.setStyleSheet("font-size: 23px; font-weight: 700;")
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

        controls_card = QFrame()
        controls_card.setObjectName("card")
        controls_layout = QVBoxLayout(controls_card)
        controls_layout.setContentsMargins(32, 28, 32, 28)
        controls_layout.setSpacing(20)

        controls_title = QLabel("SECURITY TRIGGERS")
        controls_title.setStyleSheet(
            "font-size: 12px; font-weight: 800; letter-spacing: 2px; color: #A99BCF;"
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

        button_layout = QHBoxLayout()
        button_layout.setSpacing(16)

        self.start_button = QPushButton("START PROTECTION")
        self.start_button.setObjectName("startButton")
        self.start_button.setMinimumHeight(52)
        self.stop_button = QPushButton("STOP PROTECTION")
        self.stop_button.setObjectName("stopButton")
        self.stop_button.setMinimumHeight(52)

        self.start_button.clicked.connect(self._start_protection)
        self.stop_button.clicked.connect(self._stop_protection)

        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)

        main_layout.addWidget(header)
        main_layout.addWidget(status_card)
        main_layout.addWidget(controls_card)
        main_layout.addLayout(button_layout)
        main_layout.addStretch()

        creator_footer = QWidget()
        creator_layout = QVBoxLayout(creator_footer)
        creator_layout.setContentsMargins(0, 0, 0, 0)
        creator_layout.setSpacing(7)
        creator_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        creator_name = QLabel("Made by Tawsif")
        creator_name.setStyleSheet(
            "font-size: 17px; font-weight: 800; color: #FFFFFF;"
        )
        creator_name.setAlignment(Qt.AlignmentFlag.AlignCenter)

        creator_mark = QLabel("TAWSIF")
        creator_mark.setFixedSize(46, 46)
        creator_mark.setAlignment(Qt.AlignmentFlag.AlignCenter)
        creator_mark.setStyleSheet(
            "background-color: #6840E8; color: #FFFFFF;"
            "border-radius: 23px; font-size: 9px; font-weight: 900;"
        )

        creator_copyright = QLabel("@VanishLook All Rights Reserved.")
        creator_copyright.setStyleSheet("font-size: 10px; color: #888888;")
        creator_copyright.setAlignment(Qt.AlignmentFlag.AlignCenter)

        creator_layout.addWidget(creator_name)
        creator_layout.addWidget(creator_mark, 0, Qt.AlignmentFlag.AlignCenter)
        creator_layout.addWidget(creator_copyright)
        main_layout.addWidget(creator_footer)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #101010;
            }

            QWidget {
                color: #FFFFFF;
                font-family: "Helvetica Neue", "Arial";
                font-size: 14px;
            }

            QFrame#card, QFrame#statusCard {
                background-color: #1C1B24;
                border: 1px solid #373344;
                border-radius: 16px;
            }

            QFrame#statusCard {
                border: 1px solid #59458A;
            }

            QCheckBox {
                spacing: 14px;
                padding: 10px 8px;
                font-size: 14px;
            }

            QCheckBox::indicator {
                width: 19px;
                height: 19px;
            }

            QPushButton {
                border: none;
                border-radius: 11px;
                padding: 15px;
                font-weight: 700;
            }

            QPushButton#startButton {
                background-color: #6840E8;
                color: white;
            }

            QPushButton#startButton:hover {
                background-color: #7958EF;
            }

            QPushButton#stopButton {
                background-color: #292631;
                color: #E8E3F5;
                border: 1px solid #494354;
            }

            QPushButton#stopButton:hover {
                background-color: #393443;
            }

            QPushButton:disabled {
                background-color: #302D38;
                color: #77717F;
                border: 1px solid #403B49;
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
        self.engine.update_trigger(
            trigger,
            state == Qt.CheckState.Checked.value,
        )

    def _start_protection(self):
        if not (
            self.engine.settings.get("right_hand_fist_enabled")
            or self.engine.settings.get("walk_away_enabled")
        ):
            self.status_value.setText("Protection cannot start")
            self.status_description.setText(
                "Enable at least one security trigger first."
            )
            return

        if not self.engine.start():
            self.status_value.setText("Protection failed to start")
            self.status_description.setText(
                "Camera could not start. Check camera permission and try again."
            )
            self._update_status_buttons()
            return

        self._update_status()

    def _stop_protection(self):
        self.engine.stop()
        self._update_status()

    def _update_status_buttons(self):
        running = self.engine.is_running
        self.start_button.setEnabled(not running)
        self.stop_button.setEnabled(running)

    def _update_status(self):
        running = self.engine.is_running

        if running:
            self.status_value.setText("●  Protection is currently ON")
            self.status_value.setStyleSheet("font-size: 23px; font-weight: 700; color: #73D6A0;")
            active_triggers = []
            if self.engine.settings.get("walk_away_enabled"):
                active_triggers.append("Walk-away detection")
            if self.engine.settings.get("right_hand_fist_enabled"):
                active_triggers.append("Right-hand fist detection")

            self.status_description.setText(
                "Active: " + " and ".join(active_triggers) + "."
            )
        else:
            self.status_value.setText("●  Protection is currently OFF")
            self.status_value.setStyleSheet("font-size: 23px; font-weight: 700; color: #B8B2C5;")
            self.status_description.setText(
                "Configure your security triggers and start protection."
            )

        self._update_status_buttons()

    def closeEvent(self, event):
        self.engine.stop()
        event.accept()
