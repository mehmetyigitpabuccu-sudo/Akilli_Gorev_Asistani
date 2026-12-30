import sys
from PyQt6.QtWidgets import QMainWindow, QApplication, QWidget, QMessageBox
from ui.designs.Akilli_Gorev_Asistani_Giris import Ui_Form
from ui.main_window import MainWindow
from utils.validators import sifre_gecerli_mi, eposta_gecerli_mi, sehir_gecerli_mi, kullanici_adi_gecerli_mi
from database.db_manager import DatabaseManager
from PyQt6.QtCore import QFileSystemWatcher
from config import STYLES_DIR


class LoginScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.watcher = QFileSystemWatcher([str(STYLES_DIR / "login.qss")])
        self.watcher.fileChanged.connect(self.stil_yukle)
        self.stil_yukle()

        self.ui.stackedWidget.setCurrentWidget(self.ui.pageGiris)
        self.ui.btnGirisKayit.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.pageKayit))
        self.ui.btnSifreUnuttum.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.pageSifreYenile))
        self.ui.btnKayitIptal.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.pageGiris))
        self.ui.btnYenileIptal.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.pageGiris))


        self.ui.btnGirisGirisYap.clicked.connect(self.giris_yap)
        self.ui.btnKayitKayit.clicked.connect(self.kayit_ol)
        self.ui.btnYenileGuncelle.clicked.connect(self.sifre_yenile)

        self.db = DatabaseManager()


    def giris_yap(self):
        Eposta = self.ui.txtGirisEposta.text().strip()
        Sifre = self.ui.txtGirisSifre.text().strip()


        if not Eposta or not Sifre:
            QMessageBox.warning(self,"Uyarı", "Bütün alanları doldurmanız gerekli !")
            return

        if eposta_gecerli_mi(Eposta) == False:
            QMessageBox.warning(self, "Uyarı", "E-Posta geçerli değil.")
            return


        basarili, sonuc = self.db.kullanici_dogrula(Eposta, Sifre)
        if not basarili: 
            QMessageBox.warning(self, "Uyarı", sonuc)
            return
        self.main_window = MainWindow(sonuc)
        self.main_window.show()
        self.close()




    def kayit_ol(self):
        Eposta = self.ui.txtKayitEposta.text().strip()
        Ad = self.ui.txtKayitKullaniciAdi.text().strip()
        Sifre = self.ui.txtKayitSifre.text().strip()
        Sehir = self.ui.txtKayitSehir.text().strip()


        if eposta_gecerli_mi(Eposta) == False:
            QMessageBox.warning(self, "Uyarı", "E-Posta geçerli değil.")
            return

        if kullanici_adi_gecerli_mi(Ad) == False:
            QMessageBox.warning(self, "Uyarı", "Kullanıcı adı geçerli değil.")
            return
        
        gecerli, mesaj = sifre_gecerli_mi(Sifre)
        if not gecerli:
            QMessageBox.warning(self, "Uyarı", mesaj)
            return

        if sehir_gecerli_mi(Sehir) == False:
            QMessageBox.warning(self, "Uyarı", "Şehir geçerli değil.")
            return

        basarili, mesaj = self.db.kullanici_ekle(Eposta, Ad, Sifre, Sehir)
        if not basarili:
            QMessageBox.warning(self, "Uyarı", mesaj)
        else:
            QMessageBox.information(self, "Bilgi", mesaj)
            self.ui.stackedWidget.setCurrentWidget(self.ui.pageGiris)



    def sifre_yenile(self):
        Eposta = self.ui.txtYenileEposta.text().strip()
        Sifre = self.ui.txtYenileSifre.text().strip()

        if eposta_gecerli_mi(Eposta) == False:
            QMessageBox.warning(self, "Uyarı", "E-Posta geçerli değil.")
            return

        gecerli, mesaj = sifre_gecerli_mi(Sifre)
        if not gecerli:
            QMessageBox.warning(self, "Uyarı", mesaj)
            return

        basarili, mesaj = self.db.sifre_guncelle(Eposta, Sifre)
        if not basarili:
            QMessageBox.warning(self, "Uyarı", mesaj)
        else:
            QMessageBox.information(self, "Bilgi", mesaj)
            self.ui.stackedWidget.setCurrentWidget(self.ui.pageGiris)


    def stil_yukle(self):
        dosya  = STYLES_DIR / "login.qss"
        self.setStyleSheet(dosya.read_text(encoding="utf-8"))
