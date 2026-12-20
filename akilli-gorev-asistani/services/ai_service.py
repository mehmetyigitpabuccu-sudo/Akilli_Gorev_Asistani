from google import genai
from config import GEMINI_API_KEY
from PyQt6.QtCore import QThread, pyqtSignal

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
        prompt = f"Anlık_hava: {hava}. Görevler: {gorev}. Kullanıcı: {kullanici}. Ayarlar: {ayarlar}. Kullanıcı için en fazla 2 cümlelik, kısa ,Türkçe öneri yap. "
        interaction = self.client.interactions.create(
            model = "gemini-3.5-flash-lite",
            input = prompt
        )
        return interaction.output_text


    def haftalik_ozet_uret(self, kullanici, gorev, hava, ayarlar):
        prompt = f"Anlık_hava: {hava}. Görevler: {gorev}. Kullanıcı: {kullanici}. Ayarlar: {ayarlar}. Kullanıcı programında sıkıntı bir durum varsa en fazla 2 cümlelik önerilerde bulun kısa ve Türkçe olsunlar."
        Interaction = self.client.interactions.create(
            model = "gemini-3.5-flash-lite",
            input = prompt
        )
        return Interaction.output_text


class AiWorker(QThread):
    bitti = pyqtSignal(str)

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