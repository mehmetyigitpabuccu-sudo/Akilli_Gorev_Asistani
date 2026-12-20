from PyQt6.QtWidgets import QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PyQt6.QtCore import QDateTime


class AnalyticScreens:
    def __init__(self, ui, db, kullanici):
        self.ui = ui
        self.db = db
        self.kullanici = kullanici

        self.donut_fig = Figure()
        self.donut_fig.patch.set_alpha(0)
        self.donut_canvas = FigureCanvasQTAgg(self.donut_fig)
        QVBoxLayout(self.ui.widgetDonutOran).addWidget(self.donut_canvas)
        self.sutun_fig = Figure()
        self.sutun_fig.patch.set_alpha(0)
        self.sutun_canvas = FigureCanvasQTAgg(self.sutun_fig)
        QVBoxLayout(self.ui.widgetSutunGrafik).addWidget(self.sutun_canvas)

        self.analizi_yukle()


    def analizi_yukle(self):
        tum_gorevler = self.db.gorevleri_getir(self.kullanici["eposta"])
        self.ui.lblToplamGorevAdet.setText(str(len(tum_gorevler)))

        simdi = QDateTime.currentDateTime().toString("yyyy-MM-dd HH:mm")
        gecmis = 0
        tamamlanan = 0
        kategoriler = {}
        tum_kategoriler = {}

        for g in tum_gorevler:
            gorev_zamani = f'{g["tarih"]} {g["saat"]}'
            kat = g["kategori"]
            tum_kategoriler[kat] = tum_kategoriler.get(kat, 0) + 1
            if not g.get("tamamlandi") and gorev_zamani < simdi:
                gecmis += 1
            if g.get("tamamlandi") == True:
                tamamlanan += 1
                kat = g["kategori"]
                kategoriler[kat] = kategoriler.get(kat, 0) + 1

        Ertelenen = len(tum_gorevler)-tamamlanan
        self.ui.lblAnalizErtelenenGorevDeger.setText(str(Ertelenen))
        self.ui.lblToplamGorevAlt.setText(f"Tamamlanan: {tamamlanan} | Bekleyen: {Ertelenen}")

        self.ui.lblAnalizErtelenenGorevBaslik.setText("Zamanı Geçmiş Görevler")
        self.ui.lblAnalizErtelenenGorevDeger.setText(str(gecmis))
        self.ui.lblAnalizErtelenenGorevAlt.hide()

        if kategoriler:
            en_cok = max(kategoriler, key=kategoriler.get)
            self.ui.lblTamamlananTur.setText(en_cok)
            self.ui.lblTamamlananAlt.setText(f"{kategoriler[en_cok]} Görev Tamamlandı")
        else:
            self.ui.lblTamamlananTur.setText("-")
            self.ui.lblTamamlananAlt.setText("-")

        self.donut_fig.clear()
        if len(tum_gorevler):
            bekleyen = len(tum_gorevler)-tamamlanan-gecmis
            veriler, etiketler, renkler = [], [], []
            for sayi, ad, renk in [
                (tamamlanan, "Tamamlandı", "#22c55e"),
                (bekleyen, "Bekliyor", "#f59e0b"),
                (gecmis, "Zamanı  Geçmiş", "#ef4444"),
                ]:
                if sayi > 0:
                    veriler.append(sayi)
                    etiketler.append(ad)
                    renkler.append(renk)
            ax = self.donut_fig.add_subplot(111)
            ax.pie(veriler, labels=etiketler, autopct="%1.0f%%", wedgeprops={"width": 0.4}, colors=renkler, textprops={"color": "#64748b", "fontsize": 11}, pctdistance=0.8)
            self.donut_canvas.draw()
            self.sutun_fig.clear()
            ax2 = self.sutun_fig.add_subplot(111)
            if tum_kategoriler: 
                ax2.bar(tum_kategoriler.keys(), tum_kategoriler.values(),color="#3b82f6", width=0.5)
                ax2.set_facecolor("none")
                ax2.tick_params(colors="#64748b")
                ax2.yaxis.get_major_locator().set_params(integer=True)
                ax2.spines["top"].set_visible(False)
                ax2.spines["right"].set_visible(False)
                self.sutun_canvas.draw()
