from PyQt6.QtWidgets import QHeaderView, QTableWidgetItem, QCheckBox, QAbstractItemView, QFrame, QLabel, QVBoxLayout
from PyQt6.QtCore import QDate
from services.weather_service import WeatherService
from services.ai_service import AiService, AiWorker

class DashboardScreen:
    def __init__(self, ui, db, kullanici):
        self.ui = ui
        self.db = db
        self.kullanici = kullanici
        self.weather = WeatherService()
        self.ai = AiService()
        self.worker = None
        
        self.ui.lblDashboardAiOzetBaslik.setMaximumWidth(300)
        self.ui.tableGunlukGorevler.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.ui.tableGunlukGorevler.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.ui.tabHavaDurumu.setCurrentWidget(self.ui.tabGunluk)
        self.bekleyen_oneri = None
        self.ui.btnAiOzetOnay.hide()
        self.ui.btnAiOzetAtla.hide()

        self.ui.btnAiOzetOnay.clicked.connect(self.oneriyi_onayla)
        self.ui.btnAiOzetAtla.clicked.connect(self.oneriyi_atla)
        self.gunluk_gorevleri_yukle()
        self.hava_durumu_yukle()
        self.ai_ozet_yukle()

    def ai_ozet_yukle(self):
        if self.worker and self.worker.isRunning():
            return
        self.ui.lblDashboardAiOzetMetin.setText("✨ AI önerisi hazırlanıyor...")
        self.worker = AiWorker(self.ai.gunluk_ozet_uret, self.kullanici["kullanici_adi"], self.bugunku, {"anlik": self.hava, "saatlik": self.saatlik, "gunluk": self.gunluk}, self.kullanici.get("ayarlar", {}))
        self.worker.bitti.connect(self.ai_sonuc_geldi)
        self.worker.start()


    def gunluk_gorevleri_yukle(self):
        bugun = QDate.currentDate().toString("yyyy-MM-dd")
        tum_gorevler = self.db.gorevleri_getir(self.kullanici["eposta"])
        self.tum_gorevler = tum_gorevler

        bugunku = []
        for g in tum_gorevler:
            if g["tarih"] == bugun:
                bugunku.append(g)

        self.ui.tableGunlukGorevler.setRowCount(len(bugunku))
        self.bugunku = bugunku

        for satir, gorev in enumerate(bugunku):
            self.ui.tableGunlukGorevler.setItem(satir, 0, QTableWidgetItem(gorev["saat"]))
            self.ui.tableGunlukGorevler.setItem(satir, 1, QTableWidgetItem(gorev["baslik"]))
            self.ui.tableGunlukGorevler.setItem(satir, 2, QTableWidgetItem(gorev["kategori"]))
            self.ui.tableGunlukGorevler.setItem(satir, 3, QTableWidgetItem(gorev["mekan"]))

            if gorev.get("tamamlandi"):
                durum = "Tamamlandı"
            else:
                durum = "Bekliyor"

            self.ui.tableGunlukGorevler.setItem(satir, 4, QTableWidgetItem(durum))
            chk = QCheckBox()
            chk.setChecked(gorev.get("tamamlandi", False))
            chk.stateChanged.connect(lambda durum, g_id = gorev["_id"]: self.durum_degistir(g_id, durum == 2))
            self.ui.tableGunlukGorevler.setCellWidget(satir, 5, chk)


    def durum_degistir(self, gorev_id, tamamlandi):
        self.db.gorev_durum_guncelle(gorev_id, tamamlandi)
        self.gunluk_gorevleri_yukle()



    def hava_karti_olustur(self, ust_yazi, ikon_yazi, sicaklik_yazi):
        hava_karti = QFrame()
        saat = QLabel(ust_yazi)
        ikon = QLabel(ikon_yazi)
        sicaklik = QLabel(f"{sicaklik_yazi} °C")
        layout = QVBoxLayout(hava_karti)
        layout.addWidget(saat)
        layout.addWidget(ikon)
        layout.addWidget(sicaklik)
        hava_karti.setFrameShape(QFrame.Shape.StyledPanel)
        return hava_karti


    def hava_durumu_yukle(self):
        sehir = self.kullanici.get("sehir", "Istanbul")
        saatlik, gunluk = self.weather.tahmin_getir(sehir)
        self.saatlik = saatlik
        self.gunluk = gunluk
        for s in saatlik:
            kart = self.hava_karti_olustur(s["saat"], s["ikon"], s["sicaklik"])
            self.ui.horizontalLayout_8.addWidget(kart)

        for g in gunluk:
            kart = self.hava_karti_olustur(g["tarih"], g["ikon"], g["sicaklik"])
            self.ui.horizontalLayout_9.addWidget(kart)

        hava = self.weather.anlik_hava_getir(sehir)
        self.hava = hava

        self.ui.lblGunlukSehir.setText(hava["sehir"])
        self.ui.lblGunlukSicaklik.setText(f'Sıcaklık: {hava["sicaklik"]} °C')
        self.ui.lblGunkukNem.setText(f'Nem: {hava["nem"]} %')
        self.ui.lblGunlukRuzgar.setText(f'Rüzgar: {hava["ruzgar"]} km/s')


        self.ui.lblHaftalikSehir.setText(hava["sehir"])
        self.ui.lblHaftalikSicaklik.setText(f'Sıcaklık: {hava["sicaklik"]} °C')
        self.ui.lblHaftalikNem.setText(f'Nem: {hava["nem"]} %')
        self.ui.lblHaftalikRuzgar.setText(f'Rüzgar: {hava["ruzgar"]} km/s')



    def ai_sonuc_geldi(self, sonuc):
        if isinstance(sonuc, dict):
            self.ui.lblDashboardAiOzetMetin.setText(sonuc.get("mesaj", ""))
            self.bekleyen_oneri = sonuc.get("degisiklik")
            if self.bekleyen_oneri:
                self.ui.btnAiOzetOnay.show()
                self.ui.btnAiOzetAtla.show()
        else:
                self.ui.lblDashboardAiOzetMetin.setText(str(sonuc))


    def oneriyi_onayla(self):
        if not self.bekleyen_oneri:
            return
        for g in self.tum_gorevler:
                if g["baslik"].lower() == self.bekleyen_oneri["gorev_baslik"].lower():
                    self.db.gorev_guncelle(g["_id"], g["baslik"], g["kategori"], self.bekleyen_oneri["yeni_tarih"], self.bekleyen_oneri["yeni_saat"], g["mekan"])
                    self.gunluk_gorevleri_yukle()
                    break
        self.bekleyen_oneri = None
        self.ui.btnAiOzetOnay.hide()
        self.ui.btnAiOzetAtla.hide()



    def oneriyi_atla(self):
        self.bekleyen_oneri = None
        self.ui.btnAiOzetOnay.hide()
        self.ui.btnAiOzetAtla.hide()





    