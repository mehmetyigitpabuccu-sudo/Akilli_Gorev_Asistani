from pymongo import MongoClient
import hashlib
from config import MONGO_URI, MONGO_DB_NAME


class DatabaseManager:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[MONGO_DB_NAME]
        self.users = self.db["users"]


    def sifre_hashle(self, sifre):
        hashli_sifre = hashlib.sha256(sifre.encode()).hexdigest()
        return hashli_sifre

    def kullanici_ekle(self, eposta, sifre, sehir):
        mevcut = self.users.find_one({"eposta": eposta})

        if mevcut: 
            return False, "Bu e-posta zaten kayıtlı."
        hashli_sifre = self.sifre_hashle(sifre)
        self.users.insert_one({"eposta":eposta, "sifre":hashli_sifre, "sehir":sehir})

        return True, "Kayıt başarılı."




    def kullanici_dogrula(self, eposta, sifre):
        hashli_sifre = self.sifre_hashle(sifre)
        kullanici = self.users.find_one({"eposta":eposta,"sifre":hashli_sifre})

        if kullanici:
            return True, "Giriş başarılı."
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
