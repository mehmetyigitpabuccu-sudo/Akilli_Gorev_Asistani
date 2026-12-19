from PyQt6.QtWidgets import QApplication
from config import STYLES_DIR

class SettingScreen:
    def __init__(self, ui, db, kullanici):
        self.ui = ui
        self.db = db
        self.kullanici = kullanici

        self.ui.btnTemaAcik.clicked.connect(lambda: self.tema_uygula("light"))
        self.ui.btnTemaKoyu.clicked.connect(lambda: self.tema_uygula("dark"))

        ayarlar = self.kullanici.get("ayarlar", {})

        tema = ayarlar.get("tema", "dark")
        if tema == "light":
            self.ui.btnTemaAcik.setChecked(True)
        else:
            self.ui.btnTemaKoyu.setChecked(True)
        self.tema_uygula(tema)

        self.butonlar = {"spor": {"Düşük": self.ui.btnSporDusuk, "Orta": self.ui.btnSporOrta, "Yüksek": self.ui.btnSporYuksek},
                         "toplanti": {"Düşük": self.ui.btnToplantiDusuk, "Orta": self.ui.btnToplantiOrta, "Yüksek": self.ui.btnToplantiYuksek},
                         "akademik": {"Düşük": self.ui.btnAkademikDusuk, "Orta": self.ui.btnAkademikOrta, "Yüksek": self.ui.btnAkademkYuksek},
                         "eglence": {"Düşük": self.ui.btnEglenceDusuk, "Orta": self.ui.btnEglenceOrta, "Yüksek": self.ui.btnEglenceYuksek},
                         "dis_mekan": {"Düşük": self.ui.btnDisDusuk, "Orta": self.ui.btnDisOrta, "Yüksek": self.ui.btnDisYuksek}
                         }


        for kat, seviyeler in self.butonlar.items():
            secili = ayarlar.get(kat, "Orta")
            seviyeler[secili].setChecked(True)

            for sev, btn in seviyeler.items():
                btn.clicked.connect(lambda checked, k=kat, s=sev: self.db.ayar_guncelle(self.kullanici["eposta"], k, s))


    def tema_uygula(self, tema_adi):
        dosya = STYLES_DIR / f"{tema_adi}.qss"
        QApplication.instance().setStyleSheet(dosya.read_text(encoding="utf-8"))
        self.db.ayar_guncelle(self.kullanici["eposta"], "tema", tema_adi)