# 🍳 Mutfak Asistanı

### Tarif ve Mutfak Stok Takip Sistemi

## 📌 Proje Hakkında

Mutfak Asistanı, Görsel Programlama dersi kapsamında geliştirilen bir masaüstü uygulamasıdır.

Projenin amacı, kullanıcıların mutfaklarındaki ürünleri takip etmelerini, yemek tariflerini kaydetmelerini, eksik malzemeleri belirlemelerini ve alışveriş listesi oluşturmalarını sağlamaktır.

Bu uygulama ile mutfak yönetiminin kolaylaştırılması, gereksiz alışverişin ve gıda israfının azaltılması hedeflenmektedir.

## 🚀 Projenin Özellikleri

### 1. Ana Sayfa
- Stoktaki ürün sayısını görüntüleme
- Kayıtlı tarif sayısını görüntüleme
- Eksik malzeme sayısını görüntüleme
- Diğer bölümlere hızlı erişim

### 2. Stok Yönetimi
- Yeni ürün ekleme
- Ürün bilgilerini güncelleme
- Ürün silme
- Ürün adına göre arama
- Ürün adı ve kategoriye göre birlikte filtreleme
- Her ürün için minimum stok miktarı belirleme
- Mevcut miktar minimum stok seviyesine eşit veya daha düşük olduğunda kritik stok uyarısı
- Sadece kritik stokları görüntüleme
- Kategori, miktar ve birim bilgilerini kaydetme

### 3. Tarif Yönetimi
- Yeni yemek tarifleri oluşturma
- Tariflere birden fazla malzeme ekleme
- Tariflerin hazırlanışını kaydetme
- Tarif güncelleme ve silme

### 4. Akıllı Eksik Malzeme Kontrolü
- Tarif malzemelerini mevcut stokla karşılaştırma
- Eksik malzeme miktarlarını otomatik hesaplama
- Kilogram ve gram arasında birim dönüşümü
- Litre ve mililitre arasında birim dönüşümü

### 5. Alışveriş Listesi
- Eksik malzemeleri alışveriş listesine aktarma
- Tekrarlanan aktarımlarda aynı bekleyen malzemenin miktarının gereksiz yere artmasını önleme
- Satın alınan malzemeleri işaretleme
- Seçili malzemeyi silme
- Alışveriş listesini temizleme

### 6. İstatistikler
- Toplam ürün sayısı
- Toplam tarif sayısı
- Alınacak malzeme sayısı
- Alınan malzeme sayısı
- Dinamik kategori dağılım grafikleri

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python 3.10 | Uygulamanın programlanması |
| PyQt5 | Grafiksel kullanıcı arayüzü |
| Qt Designer | Arayüz tasarımı |
| SQLite | Verilerin kalıcı olarak saklanması |
| JSON | Tarif malzemelerinin saklanması |
| VS Code | Kod geliştirme ortamı |
| Git ve GitHub | Sürüm kontrolü |

## 🎨 Arayüz Tasarımı

Uygulamanın arayüzü Qt Designer kullanılarak hazırlanmıştır.

Evangelion renk paletinden ilham alınarak koyu mor ve yeşil tonları tercih edilmiştir. Kullanıcı dostu bir tasarım oluşturmak amacıyla menü butonları, bilgi kartları, grafikler ve Türkçe mesaj pencereleri kullanılmıştır.

## 📂 Proje Dosyaları

| Dosya | Açıklama |
|---|---|
| arayuz.py | Ana uygulama ve kullanıcı arayüzü işlemleri |
| mutfak.ui | Qt Designer arayüz tasarımı |
| main.py | Veritabanı sınıfı ve önceki stok yönetimi altyapısı |
| tarif.py | Tarif yönetiminin önceki geliştirme altyapısı |
| mutfak.db | Uygulama çalıştırıldığında oluşturulan SQLite veritabanı |
| .gitignore | GitHub'a yüklenmeyecek dosyaların belirlenmesi |
| README.md | Proje tanıtımı ve kullanım bilgileri |

## 💻 Kurulum ve Çalıştırma

Bilgisayarda Python 3.10 kurulu olmalıdır.

PyQt5 kütüphanesini yüklemek için terminalde aşağıdaki komut çalıştırılır:

```bash
py -3.10 -m pip install PyQt5
```

Proje klasöründe uygulamayı başlatmak için:

```bash
py -3.10 arayuz.py
```

Veritabanı uygulama tarafından otomatik olarak oluşturulur.

## 🧪 Test Süreci

Uygulamanın temel özellikleri manuel olarak test edilmiştir.

- Ürün ekleme, güncelleme ve silme
- Tarif ekleme, güncelleme ve silme
- Eksik malzeme hesaplama
- Birim dönüşümleri
- Alışveriş listesi işlemleri
- Verilerin kalıcı olarak saklanması
- İstatistiklerin güncellenmesi
- Stok yönetiminde hatalı veri girişlerinin kontrolü

Kritik stok tespiti ve stok miktarı artırıldığında durumun Yeterli olarak güncellenmesi manuel olarak test edilmiştir. Kategori filtresi, birleşik filtreleme, kritik stok filtresi, minimum stok değerlerinin kalıcılığı ve diğer ek sınır durum testleri henüz tamamlanmamıştır.

## 📈 Gelecekte Yapılabilecek Geliştirmeler

- Ürünlerin son kullanma tarihlerinin takibi
- Son kullanma tarihi yaklaşan ürünler için bildirim sistemi
- Mevcut malzemelere göre yemek önerileri
- Kullanıcı hesapları
- Mobil uygulama desteği

## 🎓 Proje Bilgileri

**Proje Adı:** Mutfak Asistanı

**Ders:** Görsel Programlama

**Bölüm:** Yazılım Mühendisliği

**Proje Türü:** Masaüstü Uygulaması

---

Python, PyQt5, Qt Designer ve SQLite kullanılarak geliştirilmiştir.
## 📸 Uygulama Ekran Görüntüleri

### Ana Sayfa
![Ana Sayfa](screenshots/ana_sayfa.png)

### Stok Yönetimi
Minimum stok, kritik stok durumu ve kategori filtreleme alanlarını içeren güncel ekran.

![Stok Yönetimi](screenshots/stok.png)

### Tarif Yönetimi
![Tarif Yönetimi](screenshots/tarifler.png)

### Eksik Malzemeler
![Eksik Malzemeler](screenshots/eksik_malzemeler.png)

### Alışveriş Listesi
![Alışveriş Listesi](screenshots/alisveris.png)

### İstatistikler
![İstatistikler](screenshots/istatistikler.png)