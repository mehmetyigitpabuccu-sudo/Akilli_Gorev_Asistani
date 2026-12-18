from PyQt6.QtWidgets import QHeaderView

class DashboardScreen:
    def __init__(self, ui, db, kullanici):
        self.ui = ui
        self.db = db
        self.kullanici = kullanici


        self.ui.tableGunlukGorevler.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)