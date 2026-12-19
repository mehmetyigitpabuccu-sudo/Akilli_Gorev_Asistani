import requests
from config import OPENWEATHER_API_KEY
from datetime import datetime, timedelta

class WeatherService:
    def anlik_hava_getir(self, sehir):
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {"q": sehir, "appid": OPENWEATHER_API_KEY, "units": "metric", "lang": "tr"}
        cevap = requests.get(url, params=params, timeout=5)

        if cevap.status_code != 200:
            return None
        veri = cevap.json()
        return{"sehir": veri["name"], "sicaklik": round(veri["main"]["temp"]), "nem": (veri["main"]["humidity"]), "ruzgar": round(veri["wind"]["speed"]*3.6), "aciklama": veri["weather"][0]["description"], "ikon": self.ikon_sec(veri["weather"][0]["main"]), "lat": veri["coord"]["lat"], "lon": veri["coord"]["lon"]}


    def wmo_ikon_sec(self, kod):
        if kod == 0:
            return "☀️"
        if kod == 1:
            return "🌤️"
        if kod == 2:
            return "⛅"
        if kod == 3:
            return "☁️"
        if kod in [45, 48]:
            return "🌫️"
        if kod in [51, 53, 55, 61, 63, 65, 80, 81, 82]:
            return "🌧️"
        if kod in [71, 73, 75, 77]:
            return "❄️"
        return "🌤️"





    def ikon_sec(self, durum):
        ikonlar = {"Clear": "☀️", "Clouds": "☁️", "Rain": "🌧️", "Drizzle": "🌧️", "Snow": "❄️"}
        return ikonlar.get(durum, "🌤️")


    def tahmin_getir(self, sehir):
        url = "https://api.openweathermap.org/data/2.5/forecast"
        params = {"q": sehir, "appid": OPENWEATHER_API_KEY, "units": "metric", "lang": "tr"}
        cevap = requests.get(url, params=params, timeout=5)

        if cevap.status_code != 200:
            return [], []
        liste = cevap.json()["list"]

        saatlik = []
        for kayit in liste[:8]:
            zaman = datetime.strptime(kayit["dt_txt"], "%Y-%m-%d %H:%M:%S") + timedelta(hours=3)

            saatlik.append({"saat":  zaman.strftime("%H:%M"),
                            "sicaklik": round(kayit["main"]["temp"]),
                            "aciklama": kayit["weather"][0]["description"],
                            "ikon": self.ikon_sec(kayit["weather"][0]["main"])})

        gunluk = []
        gorulen_gunler = set()
        for kayit in liste:
            tarih = kayit["dt_txt"][:10]
            if tarih not in gorulen_gunler and "12:00:00" in kayit["dt_txt"]:
                gorulen_gunler.add(tarih)
                gunluk.append({"tarih": tarih,
                               "sicaklik": round (kayit["main"]["temp"]),
                                "aciklama": kayit["weather"][0]["description"],
                                "ikon": self.ikon_sec(kayit["weather"][0]["main"])})


        return saatlik, gunluk


    def haftalik_tahmin_getir(self, lat, lon):
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,weathercode",
            "timezone": "auto",
            "forecast_days": 7
        }
        cevap = requests.get(url, params=params, timeout=5)
        if cevap.status_code != 200:
            return []

        daily = cevap.json()["daily"]
        sonuc = []
        for i in range(len(daily["time"])):
            sonuc.append({
                "tarih": daily["time"][i],
                "sicaklik": round(daily["temperature_2m_max"][i]),
                "ikon": self.wmo_ikon_sec(daily["weathercode"][i])
            })
        return sonuc


