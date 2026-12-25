# 🍳 Mutfak Asistanı
### Tarif ve Mutfak Stok Takip Sistemi

## 📌 Proje Hakkında

Mutfak Asistanı, Görsel Programlama dersi kapsamında Python ve PyQt5 kullanılarak geliştirilmiş bir masaüstü uygulamasıdır.

Projenin amacı; kullanıcıların mutfaklarındaki ürünleri takip etmelerini, yemek tariflerini kaydetmelerini, eksik malzemeleri belirlemelerini ve alışveriş listesi oluşturmalarını sağlamaktır.

Uygulama, mutfak yönetimini kolaylaştırmayı, gereksiz alışverişi azaltmayı ve gıda israfının önlenmesine katkıda bulunmayı hedeflemektedir.

## 🚀 Projenin Özellikleri

### 1. Ana Sayfa
- Stoktaki ürün miktarlarını görüntüleme
- Kayıtlı tarifleri görüntüleme
- Diğer bölümlere hızlı erişim

### 2. Stok Yönetimi
- Yeni ürün ekleme
- Ürün bilgilerini güncelleme ve silme
- Ürün adına göre arama
- Minimum stok miktarı belirleme
- Kritik stok durumunu görüntüleme
- Kategori, miktar ve birim bilgilerini kaydetme

### 3. Tarif Yönetimi
- Yeni yemek tarifleri oluşturma
- Tariflere malzeme ekleme
- Tariflerin hazırlanış aşamalarını kaydetme
- Tarifleri güncelleme ve silme

### 4. Akıllı Eksik Malzeme Kontrolü
- Tarif malzemelerini mevcut stokla karşılaştırma
- Eksik malzeme miktarlarını otomatik hesaplama
- Kilogram ve gram arasında birim dönüşümü
- Litre ve mililitre arasında birim dönüşümü

### 5. Alışveriş Listesi
- Eksik malzemeleri alışveriş listesine aktarma
- Aynı malzemenin tekrar eklenmesinde miktar kontrolü
- Satın alınan malzemeleri işaretleme
- Seçili öğeyi silme
- Alışveriş listesini temizleme

### 6. İstatistikler
- Toplam ürün sayısı
- Toplam tarif sayısı
- Alınacak malzeme sayısı
- Alınmış malzeme sayısı
- Kategori dağılımını grafiklerle görüntüleme

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python 3.10 | Uygulama geliştirme |
| PyQt5 | Grafiksel kullanıcı arayüzü |
| Qt Designer | Arayüz tasarımı |
| MongoDB | Verilerin kalıcı olarak saklanması |
| PyMongo | Python ile MongoDB bağlantısı |
| JSON | Yapılandırılmış veri |
| VS Code | Kod geliştirme ortamı |
| Git ve GitHub | Sürüm kontrolü |

## 🎨 Arayüz Tasarımı

Uygulamanın arayüzü Qt Designer ve PyQt5 kullanılarak oluşturulmuştur.

Evangelion renk paletinden ilham alınarak koyu mor ve yeşil tonları tercih edilmiştir. Kullanıcı dostu bir tasarım için menü butonları, bilgi kartları, tablolar ve Türkçe mesaj pencereleri kullanılmıştır.

## 📂 Proje Dosyaları

| Dosya | Açıklama |
|---|---|
| `arayuz.py` | Ana uygulama ve kullanıcı işlemleri |
| `mutfak.ui` | Qt Designer arayüz tasarımı |
| `main.py` | MongoDB bağlantısı ve veritabanı işlemleri |
| `tarif.py` | Tarif yönetimi işlemleri |
| `README.md` | Proje tanıtımı ve kullanım bilgileri |

## 💻 Kurulum ve Çalıştırma

### Gereksinimler
- Python 3.10
- MongoDB Server
- PyQt5
- PyMongo

### 1. Gerekli paketleri yükleyin

```bash
py -3.10 -m pip install PyQt5 pymongo
```

### 2. MongoDB'yi başlatın

MongoDB Server bilgisayarda kurulu ve çalışır durumda olmalıdır.

Bağlantı adresi:

```text
mongodb://localhost:27017
```

Veritabanı adı: `MutfakAsistani`

Koleksiyonlar:
- `urunler`
- `tarifler`
- `alisveris`

### 3. Uygulamayı çalıştırın

Proje klasöründe terminali açıp şu komutu çalıştırın:

```bash
py -3.10 arayuz.py
```

## 🧪 Test Süreci

Uygulamanın temel özellikleri manuel olarak test edilmiştir:

- Ürün ekleme, listeleme, güncelleme ve silme
- Tarif ekleme, listeleme, güncelleme ve silme
- Eksik malzeme hesaplama
- Alışveriş listesine malzeme aktarma
- Alınan malzemeleri işaretleme
- MongoDB üzerinde verilerin kalıcı olarak saklanması
- İstatistiklerin güncellenmesi

Temel kullanım senaryoları başarıyla test edilmiştir. Kategori filtreleme, birleşik arama ve tüm sınır durumları için ek testler yapılması planlanmaktadır.

## 📈 Gelecekte Yapılabilecek Geliştirmeler

- Ürünlerin son kullanma tarihlerini takip etme
- Son kullanma tarihi yaklaşan ürünler için bildirim sistemi
- Mevcut stoklara göre yemek önerileri
- Kullanıcı hesapları ve giriş sistemi
- Mobil uygulama desteği

## 🎓 Proje Bilgileri

- **Proje Adı:** Mutfak Asistanı
- **Ders:** Görsel Programlama
- **Bölüm:** Yazılım Mühendisliği
- **Proje Türü:** Masaüstü Uygulaması
- **Programlama Dili:** Python
- **Veritabanı:** MongoDB

## 📸 Uygulama Ekran Görüntüleri

- Ana Sayfa
- Stok Yönetimi
- Tarif Yönetimi
- Eksik Malzemeler
- Alışveriş Listesi
- İstatistikler
## 📸 Uygulama Ekran Görüntüleri

### Ana Sayfa
![Ana Sayfa](screenshots/ana_sayfa.png)

### Stok Yönetimi
![Stok Yönetimi](screenshots/stok.png)

### Tarif Yönetimi
![Tarif Yönetimi](screenshots/tarifler.png)

### Eksik Malzemeler
![Eksik Malzemeler](screenshots/eksik_malzemeler.png)

### Alışveriş Listesi
![Alışveriş Listesi](screenshots/alisveris.png)

### İstatistikler
![İstatistikler](screenshots/istatistikler.png)