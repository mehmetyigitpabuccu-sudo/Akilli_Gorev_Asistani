# Akıllı Görev ve Zaman Yönetimi Asistanı

PyQt tabanlı, MongoDB, OpenWeatherMap ve Google Gemini API destekli masaüstü görev ve zaman yönetimi uygulaması.

## Kurulum

1. Sanal ortam oluşturun ve aktif edin:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Bağımlılıkları yükleyin:
   ```powershell
   pip install -r requirements.txt
   ```
3. `.env.example` dosyasını `.env` olarak kopyalayıp `MONGO_URI` (yerel MongoDB veya MongoDB Atlas) ve API anahtarlarınızı girin.
4. Uygulamayı başlatın:
   ```powershell
   python main.py
   ```
