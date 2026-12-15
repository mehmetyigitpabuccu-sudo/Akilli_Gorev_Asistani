import sys
from PyQt6.QtWidgets import QMainWindow
from ui.designs.Akilli_Gorev_Asistani import Ui_MainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)