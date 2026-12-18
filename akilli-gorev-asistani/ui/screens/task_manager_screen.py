from PyQt6.QtWidgets import QTableWidgetItem, QPushButton, QWidget, QHBoxLayout, QHeaderView
from PyQt6.QtCore import QDate, QTime

class TaskManagerScreen:
    def __init__(self, ui, db, kullanici):
        self.ui = ui
        self.db = db
        self.kullanici = kullanici

        self.ui.tableGorevler.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.ui.frame_5.hide()
        self.duzenlenen_id = None
        self.ui.lblGorevEkleUyari.hide()
        self.ui.btnKaydetGuncelle.clicked.connect(self.gorev_kaydet)
        self.ui.btnIptal.clicked.connect(self.formu_temizle)
        self.ui.txtAramaGorevAdi.textChanged.connect(self.gorevleri_yukle)
        self.ui.cmbAramaMekan.currentIndexChanged.connect(self.gorevleri_yukle)
        self.ui.cmbAramaKategori.currentIndexChanged.connect(self.gorevleri_yukle)
        self.ui.btnYeniGorevEkle.clicked.connect(self.formu_temizle)
        self.ui.btnYeniGorevEkle.clicked.connect(self.ui.frame_5.show)
        self.gorevleri_yukle()
        self.formu_temizle()


    def gorev_kaydet(self):
        baslik = self.ui.txtGorevEkleGorevAd.toPlainText().strip()
        kategori = self.ui.cmbGorevEkleKategori.currentText()
        tarih = self.ui.dateGorevEkle.date().toString("yyyy-MM-dd")
        saat = self.ui.timeGorevEkle.time().toString("HH:mm")
        mekan = self.ui.cmbGorevEkleMekan.currentText()

        if not baslik or self.ui.cmbGorevEkleKategori.currentIndex() == 0 or self.ui.cmbGorevEkleMekan.currentIndex() == 0:
            self.ui.lblGorevEkleUyari.show()
            return
        else:
            self.ui.lblGorevEkleUyari.hide()
        if self.duzenlenen_id is None:
            self.db.gorev_ekle(self.kullanici["eposta"], baslik, kategori, tarih, saat, mekan)
        else:
            self.db.gorev_guncelle(self.duzenlenen_id, baslik, kategori, tarih, saat, mekan)

        self.formu_temizle()
        self.gorevleri_yukle()


    def gorevleri_yukle(self):
        gorevler = self.db.gorevleri_getir(self.kullanici["eposta"])

        arama = self.ui.txtAramaGorevAdi.toPlainText().strip().lower()
        mekan = self.ui.cmbAramaMekan.currentText()
        kategori = self.ui.cmbAramaKategori.currentText()


        filtrelenmis = []
        for g in gorevler:
            if arama and arama not in g["baslik"].lower():
                continue
            if self.ui.cmbAramaMekan.currentIndex() !=0 and g["mekan"] != mekan:
                continue
            if self.ui.cmbAramaKategori.currentIndex() != 0 and g["kategori"] != kategori:
                continue
            filtrelenmis.append(g)



        self.ui.tableGorevler.setRowCount(len(filtrelenmis))

        for satir, gorev in enumerate(filtrelenmis):
            self.ui.tableGorevler.setItem(satir, 0, QTableWidgetItem(gorev["baslik"]))
            self.ui.tableGorevler.setItem(satir, 1, QTableWidgetItem(f'{gorev["tarih"]} {gorev["saat"]}'))
            self.ui.tableGorevler.setItem(satir, 2, QTableWidgetItem(gorev["kategori"]))
            self.ui.tableGorevler.setItem(satir, 3, QTableWidgetItem(gorev["mekan"]))

            btn_sil = QPushButton("Sil")
            kutu = QWidget()
            layout = QHBoxLayout(kutu)
            layout.setContentsMargins(2, 2, 2, 2)
            btn_duzenle = QPushButton("Düzenle")
            btn_duzenle.clicked.connect(lambda checked, g=gorev: self.gorev_duzenle_doldur(g))
            layout.addWidget(btn_sil)
            layout.addWidget(btn_duzenle)
            btn_sil.clicked.connect(lambda checked, g_id=gorev["_id"]: self.gorev_sil(g_id))
            self.ui.tableGorevler.setCellWidget(satir, 4, kutu)



    def gorev_sil(self, gorev_id):
        self.db.gorev_sil(gorev_id)
        self.gorevleri_yukle()


    def formu_temizle(self):
        self.ui.txtGorevEkleGorevAd.clear()
        self.ui.cmbGorevEkleKategori.setCurrentIndex(0)
        self.ui.dateGorevEkle.setDate(QDate.currentDate())
        self.ui.timeGorevEkle.setTime(QTime.currentTime())
        self.ui.cmbGorevEkleMekan.setCurrentIndex(0)
        self.ui.lblGorevEkleUyari.hide()
        self.duzenlenen_id = None
        self.ui.frame_5.hide()



    def gorev_duzenle_doldur(self,gorev):
        self.duzenlenen_id = gorev["_id"]
        self.ui.txtGorevEkleGorevAd.setPlainText(gorev["baslik"])
        self.ui.cmbGorevEkleKategori.setCurrentText(gorev["kategori"])
        self.ui.cmbGorevEkleMekan.setCurrentText(gorev["mekan"])
        self.ui.dateGorevEkle.setDate(QDate.fromString(gorev["tarih"], "yyyy-MM-dd"))
        self.ui.timeGorevEkle.setTime(QTime.fromString(gorev["saat"], "HH:mm"))
        self.ui.frame_5.show()

