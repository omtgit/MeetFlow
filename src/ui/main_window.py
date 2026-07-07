from PySide6.QtWidgets import QMainWindow

from src.ui.pages.home_page import HomePage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("MeetFlow")
        self.resize(1100, 700)

        self.home_page = HomePage()

        self.setCentralWidget(self.home_page)