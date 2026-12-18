def eposta_gecerli_mi(Eposta):
    if Eposta.count("@") != 1:
        return False
    if not Eposta or ' ' in Eposta:
        return False
    kullanici, alan_adi = Eposta.split("@",1)
    if not kullanici or '.' not in alan_adi:
        return False
    if alan_adi.startswith(".") or alan_adi.endswith("."):
        return False

    return True



def sifre_gecerli_mi(Sifre):
    if not Sifre:
        return False, "Şifre boş olamaz."
    if len(Sifre) < 8:
        return False, "Şifre en az 8 karakter olmalıdır."
    if not any(x.isalpha() for x in Sifre):
        return False, "Şifre en az bir harf içermelidir."
    if not any(x.isdigit() for x in Sifre):
        return False, "Şifre en az bir sayı içermelidir."
    if ' ' in Sifre:
        return False, "Şifre boşluk içermemelidir."

    return True, ""



def sehir_gecerli_mi(Sehir):
    if not Sehir:
        return False
    if len(Sehir) < 2:
        return False
    if any(x.isdigit() for x in Sehir):
        return False

    return True


def kullanici_adi_gecerli_mi(ad):
    if not ad:
        return False
    if len(ad) < 2:
        return False
    return True


