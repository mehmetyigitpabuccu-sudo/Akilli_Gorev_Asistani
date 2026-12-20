import sys
from PyQt6.QtWidgets import QMainWindow
from ui.designs.Akilli_Gorev_Asistani import Ui_MainWindow
from database.db_manager import DatabaseManager
from ui.screens.task_manager_screen import TaskManagerScreen
from ui.screens.dashboard_screen import DashboardScreen
from ui.screens.weekly_plan_screen import PlanScreen
from ui.screens.settings_screen import SettingScreen
from ui.screens.analytics_screen import AnalyticScreens


class MainWindow(QMainWindow):
    def __init__(self, kullanici):
        super().__init__()
        self.ui = Ui_MainWindow()

        self.kullanici = kullanici

        self.ui.setupUi(self)
        self.db = DatabaseManager()
        self.task_manager = TaskManagerScreen(self.ui, self.db, self.kullanici)
        self.dashboard = DashboardScreen(self.ui, self.db, self.kullanici)
        self.weekly_plan = PlanScreen(self.ui, self.db, self.kullanici)
        self.settings = SettingScreen(self.ui, self.db, self.kullanici)
        self.analytic = AnalyticScreens(self.ui, self.db, self.kullanici)
        self.ui.lblProfilAd.setText(self.kullanici.get("kullanici_adi", "Kullanıcı"))
        self.ui.pages.setCurrentWidget(self.ui.pageDashBoard)



        self.ui.btnDashboard.clicked.connect(lambda: self.ui.pages.setCurrentWidget(self.ui.pageDashBoard))
        self.ui.btnAnaliz.clicked.connect(lambda: self.ui.pages.setCurrentWidget(self.ui.pageAnalizRapor))
        self.ui.btnAyarlar.clicked.connect(lambda: self.ui.pages.setCurrentWidget(self.ui.pageAyarlar))
        self.ui.btnGorevYonetimi.clicked.connect(lambda: self.ui.pages.setCurrentWidget(self.ui.pageGorevYonetimi))
        self.ui.btnHaftalikPlan.clicked.connect(lambda: self.ui.pages.setCurrentWidget(self.ui.pageHaftalikPlan))
        self.ui.btnDashboard.clicked.connect(self.dashboard.gunluk_gorevleri_yukle)
        self.ui.btnDashboard.clicked.connect(self.dashboard.ai_ozet_yukle)
        self.ui.btnDashboard.clicked.connect(self.dashboard.ai_ozet_yukle)
        self.ui.btnHaftalikPlan.clicked.connect(self.weekly_plan.haftayi_yukle)
        self.ui.btnAnaliz.clicked.connect(self.analytic.analizi_yukle)