from PyQt6.QtWidgets import QTableWidget
from services.weather_service import WeatherService
from PyQt6.QtCore import QDate
from services.ai_service import AiService, AiWorker



class PlanScreen:
    def __init__(self, ui, db, kullanici):
        self.ui = ui
        self.db = db
        self.kullanici = kullanici
        self.weather = WeatherService()
        self.ai = AiService()
        self.worker = None
        self.ui.lblHaftalikPlanAiOzetMetin.setWordWrap(True)

        self.gunler = [(self.ui.lblPztBaslik, self.ui.lblPztTarih, self.ui.lblPztIcon, self.ui.lblPztSicaklik, self.ui.listPzt),
                       (self.ui.lblSlBaslik, self.ui.lblSlTarih, self.ui.lblSlIcon, self.ui.lblSlSicaklik, self.ui.listSl),
                       (self.ui.lblCarBaslik, self.ui.lblCarTarih, self.ui.lblCarIcon, self.ui.lblCarSicaklik, self.ui.listCar),
                       (self.ui.lblPersembeBaslik, self.ui.lblPersembeTarih, self.ui.lblPersembeIcon, self.ui.lblPersembeSicaklik, self.ui.listPersembe),
                       (self.ui.lblCumaBaslik, self.ui.lblCumaTarih, self.ui.lblCumaIcon, self.ui.lblCumaSicaklik, self.ui.listCuma),
                       (self.ui.lblCmtBaslik, self.ui.lblCmtTarih, self.ui.lblCmtIcon, self.ui.lblCmtSicaklik, self.ui.listCmt),
                       (self.ui.lblPzrBaslik, self.ui.lblPzrTarih, self.ui.lblPzrIcon, self.ui.lblPzrSicaklik, self.ui.listPzr)]


    def haftayi_yukle(self):
        bugun = QDate.currentDate()

        gun_adlari = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]

        sehir = self.kullanici.get("sehir", "Istanbul")
        gorevler = self.db.gorevleri_getir(self.kullanici["eposta"])
        anlik = self.weather.anlik_hava_getir(sehir)
        gunluk_hava = self.weather.haftalik_tahmin_getir(anlik["lat"], anlik["lon"]) if anlik else []
        hava_sozluk = {h["tarih"]: h for h in gunluk_hava}

        for i, (lbl_baslik, lbl_tarih, lbl_icon, lbl_sicaklik, lst) in enumerate(self.gunler):
            gun = bugun.addDays(i)
            lbl_tarih.setText(gun.toString("dd-MM-yyyy"))
            tarih_str = gun.toString("yyyy-MM-dd")
            lbl_baslik.setText(gun_adlari[gun.dayOfWeek()-1])

            if tarih_str in hava_sozluk:
                hava = hava_sozluk[tarih_str]
                lbl_icon.setText(hava["ikon"])
                lbl_sicaklik.setText(f'{hava["sicaklik"]} °C')
            else:
                lbl_icon.setText("-")
                lbl_sicaklik.setText("-")

            lst.clear()
            for g in gorevler:
                if g["tarih"] == tarih_str:
                    lst.addItem(f'{g["saat"]} - {g["baslik"]}')
        if self.worker and self.worker.isRunning():
            return
        self.ui.lblHaftalikPlanAiOzetMetin.setText("✨ AI önerisi hazırlanıyor...")
        self.worker = AiWorker(self.ai.haftalik_ozet_uret, self.kullanici["kullanici_adi"], gorevler, gunluk_hava, self.kullanici.get("ayarlar", {}))
        self.worker.bitti.connect(self.ui.lblHaftalikPlanAiOzetMetin.setText)
        self.worker.start()