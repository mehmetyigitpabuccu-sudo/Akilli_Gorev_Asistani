from google import genai
from config import GEMINI_API_KEY
from PyQt6.QtCore import QThread, pyqtSignal
import json

# client = genai.Client(api_key=GEMINI_API_KEY)

# interaction = client.interactions.create(
#     model = "gemini-3.5-flash",
#     input="Kütahya hava durumu nasıl?"
# )

# print(interaction.output_text)


class AiService:
    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)


    def gunluk_ozet_uret(self, kullanici, gorev, hava, ayarlar):
        prompt = (f"Anlık hava: {hava}. Görevler: {gorev}. Kullanıcı: {kullanici}. Ayarlar: {ayarlar}. "
                   'Sadece geçerli JSON döndür, başka hiçbir yazı yazma. Format: '
                   '{"mesaj": "en fazla 2 cümlelik kısa Türkçe öneri Hava durumunu görevin saatine ve türüne göre gerçekçi değerlendir (ör. yağmurlu saatte dış mekan görevi varsa, ya da kar/uygun hava yokken kartopu/kayak gibi bir etkinlik planlandıysa) mutlaka daha uygun bir gün/saat öner ve degisiklik alanını doldur.", '
                   '"degisiklik": {"gorev_baslik": "taşınacak görevin tam başlığı", "yeni_tarih": "YYYY-MM-DD", "yeni_saat": "HH:MM"}} '
                    'Eğer görev taşıma gerekmiyorsa "degisiklik": null yap.'
                 )
        interaction = self.client.interactions.create(
            model = "gemini-3.5-flash-lite",
            input = prompt
        )

        metin = interaction.output_text.strip().replace("```json", "").replace("```", "").strip()

        try:
            return json.loads(metin)
        except Exception:
            return {"mesaj": interaction.output_text, "degisiklik": None}


    def haftalik_ozet_uret(self, kullanici, gorev, hava, ayarlar):
        prompt = f"Anlık_hava: {hava}. Görevler: {gorev}. Kullanıcı: {kullanici}. Ayarlar: {ayarlar}. Kullanıcı programında sıkıntı bir durum varsa en fazla 2 cümlelik önerilerde bulun kısa ve Türkçe olsunlar."
        Interaction = self.client.interactions.create(
            model = "gemini-3.5-flash-lite",
            input = prompt
        )
        return Interaction.output_text


class AiWorker(QThread):
    bitti = pyqtSignal(object)

    def __init__(self, fonksiyon, *args):
        super().__init__()
        self.fonksiyon = fonksiyon
        self.args = args

    def run(self):
        try:
            sonuc = self.fonksiyon(*self.args)
        except Exception as e:
            print("AI HATA: ", e)
            sonuc = "AI önerisi şu an alınamadı."
        self.bitti.emit(sonuc)        