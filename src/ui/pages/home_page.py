from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox,
)


class HomePage(QWidget):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(20)

        # ---------- Status ----------
        status_group = QGroupBox("Status")
        status_layout = QVBoxLayout()

        self.status_label = QLabel("🟢 Idle")
        status_layout.addWidget(self.status_label)

        status_group.setLayout(status_layout)

        # ---------- Meeting ----------
        meeting_group = QGroupBox("Meeting")

        meeting_layout = QVBoxLayout()

        self.meeting_label = QLabel("No meeting detected")

        meeting_layout.addWidget(self.meeting_label)

        meeting_group.setLayout(meeting_layout)

        # ---------- Transcript ----------
        transcript_group = QGroupBox("Live Transcript")

        transcript_layout = QVBoxLayout()

        self.transcript_label = QLabel(
            "Waiting for transcription..."
        )

        self.transcript_label.setWordWrap(True)

        transcript_layout.addWidget(self.transcript_label)

        transcript_group.setLayout(transcript_layout)

        # ---------- Buttons ----------
        button_layout = QHBoxLayout()

        self.start_button = QPushButton("Start Listening")
        self.stop_button = QPushButton("Stop")
        self.history_button = QPushButton("History")

        self.start_button.setFixedWidth(180)
        self.stop_button.setFixedWidth(120)
        self.history_button.setFixedWidth(150)

        button_layout.addStretch()

        button_layout.addWidget(self.start_button)
        button_layout.addSpacing(12)

        button_layout.addWidget(self.stop_button)
        button_layout.addSpacing(12)

        button_layout.addWidget(self.history_button)

        button_layout.addStretch()

        # ---------- Assemble ----------
        main_layout.addWidget(status_group)
        main_layout.addWidget(meeting_group)
        main_layout.addWidget(transcript_group)
        main_layout.addStretch()
        main_layout.addLayout(button_layout)