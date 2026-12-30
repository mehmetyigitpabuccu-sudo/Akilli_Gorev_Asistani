# Akıllı Görev Asistanı — Proje Raporu

## 1. Projenin Amacı ve Genel Bakış

**Akıllı Görev Asistanı**, kullanıcıların günlük ve haftalık görevlerini düzenli bir şekilde planlamalarını, takip etmelerini ve analiz etmelerini sağlayan akıllı bir görev ve zaman yönetimi uygulamasıdır. Uygulama, klasik yapılacaklar listelerinden farklı olarak kullanıcının bulunduğu şehrin **anlık ve haftalık hava durumu verilerini** takip eder; **yapay zeka desteği** ile özellikle dış mekan görevleri için hava koşullarına göre uyarılar, planlama önerileri ve tek tıkla otomatik tarih/saat güncelleme imkanı sunar.

---

## 2. Uygulama Ekranları ve Yapılan İşlemler

Uygulama, sol tarafta yer alan sabit gezinme menüsü üzerinden erişilebilen **5 temel ekrandan** oluşmaktadır.

### 2.1. Dashboard (Ana Sayfa)

![Dashboard Ekranı](docs/screenshots/dashboard.png)

Dashboard ekranı, kullanıcının giriş yaptıktan sonra günün genel özetini tek bakışta görebilmesi için tasarlanmıştır:

- **Anlık ve Saatlik Hava Durumu Paneli:** Kullanıcının kayıtlı şehrine (ör. Kütahya) ait anlık sıcaklık, nem ve rüzgar bilgileri ile 3'er saatlik periyotlarla gün içi tahmin kartları gösterilir. Üst kısımdaki *Günlük / Haftalık* sekmeleri ile tahmin görünümü değiştirilebilir.
- **Yapay Zeka (AI) Özeti ve Otomatik Yeniden Planlama:** Günün görevleri, hava durumu tahminleri ve kullanıcının hava hassasiyeti ayarları birlikte değerlendirilerek kişiselleştirilmiş günlük öneriler üretilir. Olumsuz hava koşullarına denk gelen dış mekan görevleri tespit edildiğinde, yapay zeka alternatif tarih ve saat önerir. Kullanıcı **Onayla** butonuna tıkladığında görev otomatik olarak yeni tarih/saate taşınır; **Atla** ile öneri reddedilebilir.
- **Günlük Görevler Tablosu:** Yalnızca o güne ait görevler saat, başlık, kategori, mekan türü ve durum bilgileriyle listelenir. Sağ sütundaki onay kutuları (**Bitti**) işaretlenerek görevler anlık olarak tamamlandı durumuna geçirilebilir ve veritabanı otomatik güncellenir.

---

### 2.2. Görev Yönetimi

![Görev Yönetimi Ekranı](docs/screenshots/gorev_yonetimi.png)

Görev Yönetimi ekranı, tüm görevler üzerinde ekleme, listeleme, güncelleme, silme (CRUD) ve filtreleme işlemlerinin yapıldığı merkezdir:

- **Arama ve Filtreleme Çubuğu:** Kullanıcılar görev adına göre anlık arama yapabilir; ayrıca **Mekan Türü** (*İç Mekan / Dış Mekan*) ve **Kategori** (*Akademik, İş, Spor, Eğlence*) filtreleriyle listeyi daraltabilir.
- **Açılır Yeni Görev / Düzenleme Formu:** **Yeni Görev +** butonuna tıklandığında açılan form aracılığıyla görev başlığı, kategori, tarih, saat ve mekan türü seçilerek yeni görev eklenebilir. Mevcut bir görevin yanındaki **Düzenle** butonuna basıldığında aynı form seçili görevin bilgileriyle dolar ve **Kaydet ve Güncelle** ile değişiklikler kaydedilir.
- **Tüm Görevler Tablosu:** Kullanıcıya ait tüm görevler başlık, tarih/saat, kategori ve mekan türü bilgileriyle listelenir; her satırda **Sil** ve **Düzenle** işlem butonları bulunur.

---

### 2.3. Haftalık Plan

![Haftalık Plan Ekranı](docs/screenshots/haftalik_plan.png)

Haftalık Plan ekranı, bugünden itibaren önümüzdeki **7 günü** takvim düzeninde ve hava durumu tahminleriyle birlikte sunar:

- **7 Günlük Takvim ve Hava Durumu Kartları:** Her gün için gün adı, tarih, hava durumu ikonu ve beklenen sıcaklık değeri gösterilir. Altındaki listede o güne planlanan görevler saat sırasıyla yer alır.
- **AI Haftalık Optimizasyon Paneli:** Üst kısımda yer alan yapay zeka paneli, haftanın tamamındaki görevleri 7 günlük hava tahminiyle karşılaştırır. Yağışlı veya serin günlere denk gelen dış mekan etkinliklerini (ör. doğa yürüyüşü, halı saha maçı, bisiklet turu) ve olası saat çakışmalarını tespit ederek kullanıcıya haftalık optimizasyon önerileri sunar.

---

### 2.4. Analiz / Rapor

![Analiz ve Rapor Ekranı](docs/screenshots/analiz_rapor.png)

Analiz / Rapor ekranı, kullanıcının görev performansını ve çalışma alışkanlıklarını görsel grafikler ve özet metriklerle sunar:

- **Görev Tamamlama ve Erteleme Oranları (Halka Grafik):** Tüm görevlerin **Tamamlandı**, **Bekliyor** ve **Zamanı Geçmiş** oranlarını yüzdelik dilimler halinde görselleştirir.
- **Kategoriye Göre Görev Dağılımı (Sütun Grafiği):** Görevlerin *Akademik, İş, Spor ve Eğlence* kategorilerine göre sayısal dağılımını karşılaştırmalı olarak gösterir.
- **Özet İstatistik Kartları:** Alt kısımdaki üç kartta sırasıyla **Toplam Görev** (tamamlanan ve bekleyen kırılımıyla), **Zamanı Geçmiş Görevler** sayısı ve **En Çok Tamamlanan** kategori bilgisi anlık olarak hesaplanıp gösterilir.

---

### 2.5. Ayarlar

![Ayarlar Ekranı](docs/screenshots/ayarlar.png)

Ayarlar ekranı, uygulamanın yapay zeka davranışını ve görsel arayüzünü kullanıcı tercihlerine göre kişiselleştirmeyi sağlar:

- **Kategori Bazlı Hava Hassasiyeti:** *Spor Faaliyetleri, Toplantılar, Akademik, Eğlence* ve *Dış İşler / Resmi* kategorilerinin her biri için **Düşük, Orta** veya **Yüksek** hava hassasiyeti seçilebilir. Bu tercihler veritabanına kaydedilir ve yapay zekanın görev erteleme/taşıma önerilerini doğrudan şekillendirir.
- **Tema Ayarları:** Kullanıcılar **Açık Tema** ve **Koyu Tema** arasında tek tıkla geçiş yapabilir; seçilen tema tercihi kaydedilerek sonraki açılışlarda otomatik olarak uygulanır.

---

## 3. Sonuç

Akıllı Görev Asistanı; görev yönetimi, anlık ve haftalık hava durumu entegrasyonu, kullanıcı onaylı yapay zeka destekli yeniden planlama ve görsel performans analizlerini tek bir arayüzde birleştirerek kullanıcıların zamanlarını daha verimli ve öngörülebilir biçimde yönetmelerine olanak tanımaktadır.
