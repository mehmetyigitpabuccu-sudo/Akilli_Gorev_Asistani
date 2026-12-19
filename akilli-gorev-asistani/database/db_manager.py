from pymongo import MongoClient
import hashlib
from config import MONGO_URI, MONGO_DB_NAME


class DatabaseManager:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[MONGO_DB_NAME]
        self.users = self.db["users"]
        self.tasks = self.db["tasks"]


    def sifre_hashle(self, sifre):
        hashli_sifre = hashlib.sha256(sifre.encode()).hexdigest()
        return hashli_sifre

    def kullanici_ekle(self, eposta,kullanici_adi, sifre, sehir):
        mevcut = self.users.find_one({"eposta": eposta})

        if mevcut: 
            return False, "Bu e-posta zaten kayıtlı."
        hashli_sifre = self.sifre_hashle(sifre)
        self.users.insert_one({"eposta":eposta,"kullanici_adi": kullanici_adi,  "sifre":hashli_sifre, "sehir":sehir})

        return True, "Kayıt başarılı."




    def kullanici_dogrula(self, eposta, sifre):
        hashli_sifre = self.sifre_hashle(sifre)
        kullanici = self.users.find_one({"eposta":eposta,"sifre":hashli_sifre})

        if kullanici:
            return True, kullanici
        else:
            return False, "E-posta veya şifre hatalı."



    def sifre_guncelle(self, eposta, yeni_sifre):
        kullanici = self.users.find_one({"eposta": eposta})

        if not kullanici:
            return False, "Kullanıcı bulunamadı."
        else:
            hasli_yeni_sifre = self.sifre_hashle(yeni_sifre)
            self.users.update_one({"eposta": eposta}, {"$set":{"sifre": hasli_yeni_sifre}})
            return True, "Şifre güncellendi."




    def gorev_ekle(self, kullanici_eposta, baslik, kategori, tarih, saat, mekan):
        self.tasks.insert_one({"kullanici_eposta":kullanici_eposta, "baslik": baslik, "kategori": kategori, "tarih": tarih, "saat": saat, "mekan": mekan, "tamamlandi": False})


    def gorevleri_getir(self, kullanici_eposta):
        gorevler = list(self.tasks.find({"kullanici_eposta": kullanici_eposta}))
        return gorevler

    def gorev_sil(self, gorev_id):
        self.tasks.delete_one({"_id": gorev_id})
        

    def gorev_guncelle(self, gorev_id, baslik, kategori, tarih, saat, mekan):
        self.tasks.update_one({"_id": gorev_id}, {"$set": {"baslik": baslik, "kategori": kategori, "tarih": tarih, "saat": saat,  "mekan": mekan}})


    def gorev_durum_guncelle(self, gorev_id, tamamlandi):
        self.tasks.update_one({"_id": gorev_id}, {"$set": {"tamamlandi": tamamlandi}})


    def ayar_guncelle(self, eposta, ayar_adi, deger):
        self.users.update_one({"eposta": eposta}, {"$set": {f"ayarlar.{ayar_adi}": deger}})