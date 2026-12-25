from pymongo import MongoClient
from pathlib import Path
from tarif import TarifYonetimi

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QStackedWidget, QLineEdit, QComboBox,
    QDoubleSpinBox, QTableWidget,
    QTableWidgetItem, QFormLayout,
    QMessageBox, QHeaderView,
    QAbstractItemView
)

BUTON_STILI = """
QPushButton {
    background-color: #426653;
    color: white;
    font-size: 15px;
    padding: 15px;
    border: none;
    border-radius: 8px;
}
QPushButton:hover {
    background-color: #638b72;
}
"""

# ==========================
# 1. VERITABANI SINIFI
# ==========================


class Veritabani:

    def __init__(self):

        # MongoDB sunucusuna bağlan
        self.baglanti = MongoClient("mongodb://localhost:27017")

        # Bağlantıyı kontrol et
        self.baglanti.admin.command("ping")

        # Veritabanını seç
        self.veritabani = self.baglanti["MutfakAsistani"]

        # Koleksiyonları seç
        self.urunler = self.veritabani["urunler"]
        self.tarifler = self.veritabani["tarifler"]
        self.alisveris = self.veritabani["alisveris"]
    # Yeni ürün ID'si oluştur
    def yeni_urun_id(self):
        son_urun = self.urunler.find_one(
            {"id": {"$exists": True}},
            sort=[("id", -1)]
        )

        if son_urun:
            return son_urun["id"] + 1

        return 1
    # Ürün ekleme
    def ekle(self, ad, kategori, miktar, birim, minimum_stok=0):
        urun = {
            "id": self.yeni_urun_id(),
            "ad": ad,
            "kategori": kategori,
            "miktar": miktar,
            "birim": birim,
            "minimum_stok": minimum_stok
        }

        self.urunler.insert_one(urun)
    # Ürün listeleme
    def listele(self):
       urunler = self.urunler.find({"id": {"$exists": True}}).sort("id", 1)

       return [
        (
            urun["id"],
            urun["ad"],
            urun["kategori"],
            urun["miktar"],
            urun["birim"],
            urun.get("minimum_stok", 0)
        )
        for urun in urunler
    ]
    # Ürün güncelleme
    def guncelle(self, urun_id, ad, kategori, miktar, birim, minimum_stok=None):

        bilgiler = {
            "ad": ad,
            "kategori": kategori,
            "miktar": miktar,
            "birim": birim
        }

        if minimum_stok is not None:
            bilgiler["minimum_stok"] = minimum_stok

        self.urunler.update_one(
            {"id": urun_id},
            {"$set": bilgiler}
        )

    # Ürün silme
    def sil(self, urun_id):

        self.urunler.delete_one(
            {"id": urun_id}
        )

    # Veritabanı bağlantısını kapatma
    def kapat(self):

        self.baglanti.close()

# ==========================
# 2. STOK YONETIMI SINIFI
# ==========================

class StokYonetimi(QWidget):

    def __init__(self, veritabani):

        super().__init__()

        self.veritabani = veritabani

        layout = QVBoxLayout()

        baslik = QLabel("Stok Yönetimi")
        baslik.setStyleSheet(
            "font-size: 28px; color: #29483c;"
        )

        layout.addWidget(baslik)

        self.urun_adi = QLineEdit()
        self.urun_adi.setPlaceholderText(
            "Ürün adını giriniz"
        )

        self.kategori = QComboBox()

        self.kategori.addItems([
            "Sebze",
            "Meyve",
            "Süt ürünleri",
            "Et ürünleri",
            "Temel gıda",
            "Baharat",
            "Diğer"
        ])

        self.miktar = QDoubleSpinBox()
        self.miktar.setRange(0.01, 100000)
        self.miktar.setDecimals(2)
        self.miktar.setValue(1)

        self.birim = QComboBox()

        self.birim.addItems([
            "Adet", "Kg", "Gram", "Litre", "Ml"
        ])

        form = QFormLayout()

        form.addRow("Ürün Adı:", self.urun_adi)
        form.addRow("Kategori:", self.kategori)
        form.addRow("Miktar:", self.miktar)
        form.addRow("Birim:", self.birim)

        layout.addLayout(form)

        ekle_buton = QPushButton("+ Ürün Ekle")
        ekle_buton.setStyleSheet(BUTON_STILI)

        layout.addWidget(ekle_buton)

        self.arama = QLineEdit()

        self.arama.setPlaceholderText(
            "Ürün adına göre ara..."
        )

        layout.addWidget(self.arama)

        self.tablo = QTableWidget()

        self.tablo.setColumnCount(4)

        self.tablo.setHorizontalHeaderLabels([
            "Ürün Adı",
            "Kategori",
            "Miktar",
            "Birim"
        ])

        self.tablo.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tablo.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self.tablo.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.tablo.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        self.tablo.setAlternatingRowColors(True)

        layout.addWidget(self.tablo)

        guncelle_buton = QPushButton("Ürün Güncelle")
        sil_buton = QPushButton("Ürün Sil")

        guncelle_buton.setStyleSheet(BUTON_STILI)

        sil_buton.setStyleSheet("""
            QPushButton {
                background-color: #b94a48;
                color: white;
                padding: 15px;
                font-size: 15px;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #d15b59;
            }
        """)

        islem_layout = QHBoxLayout()

        islem_layout.addWidget(guncelle_buton)
        islem_layout.addWidget(sil_buton)

        layout.addLayout(islem_layout)

        self.setLayout(layout)

        ekle_buton.clicked.connect(self.urun_ekle)

        guncelle_buton.clicked.connect(
            self.urun_guncelle
        )

        sil_buton.clicked.connect(self.urun_sil)

        self.tablo.cellClicked.connect(
            self.urun_sec
        )

        self.arama.textChanged.connect(
            lambda metin: self.urunleri_listele()
        )

        self.urunleri_listele()

    # FORM TEMIZLEME

    def form_temizle(self):

        self.urun_adi.clear()
        self.kategori.setCurrentIndex(0)
        self.miktar.setValue(1)
        self.birim.setCurrentIndex(0)
        self.tablo.clearSelection()

    # URUN LISTELEME

    def urunleri_listele(self):

        self.tablo.setRowCount(0)

        urunler = self.veritabani.listele()

        aranan = self.arama.text().casefold()

        for urun in urunler:

            if aranan not in urun[1].casefold():
                continue

            satir = self.tablo.rowCount()

            self.tablo.insertRow(satir)

            ad_hucresi = QTableWidgetItem(urun[1])

            ad_hucresi.setData(
                Qt.UserRole, urun[0]
            )

            self.tablo.setItem(satir, 0, ad_hucresi)

            self.tablo.setItem(
                satir, 1, QTableWidgetItem(urun[2])
            )

            self.tablo.setItem(
                satir, 2, QTableWidgetItem(str(urun[3]))
            )

            self.tablo.setItem(
                satir, 3, QTableWidgetItem(urun[4])
            )

    # URUN EKLEME

    def urun_ekle(self):

        ad = self.urun_adi.text().strip()

        if not ad:

            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen ürün adını giriniz."
            )

            return

        self.veritabani.ekle(
            ad,
            self.kategori.currentText(),
            self.miktar.value(),
            self.birim.currentText()
        )

        self.arama.clear()
        self.urunleri_listele()
        self.form_temizle()

        QMessageBox.information(
            self,
            "Başarılı",
            "Ürün kaydedildi."
        )

    # URUN SECME

    def urun_sec(self, satir, sutun):

        self.urun_adi.setText(
            self.tablo.item(satir, 0).text()
        )

        self.kategori.setCurrentText(
            self.tablo.item(satir, 1).text()
        )

        self.miktar.setValue(
            float(self.tablo.item(satir, 2).text())
        )

        self.birim.setCurrentText(
            self.tablo.item(satir, 3).text()
        )

    def secilen_id(self):

        secilenler = (
            self.tablo.selectionModel().selectedRows()
        )

        if not secilenler:
            return None

        satir = secilenler[0].row()

        return self.tablo.item(
            satir, 0
        ).data(Qt.UserRole)

    # URUN GUNCELLEME

    def urun_guncelle(self):

        urun_id = self.secilen_id()

        if urun_id is None:

            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen bir ürün seçiniz."
            )

            return

        ad = self.urun_adi.text().strip()

        if not ad:

            QMessageBox.warning(
                self,
                "Uyarı",
                "Ürün adı boş olamaz."
            )

            return

        self.veritabani.guncelle(
            urun_id,
            ad,
            self.kategori.currentText(),
            self.miktar.value(),
            self.birim.currentText()
        )

        self.urunleri_listele()
        self.form_temizle()

        QMessageBox.information(
            self,
            "Başarılı",
            "Ürün güncellendi."
        )

    # URUN SILME

    def urun_sil(self):

        urun_id = self.secilen_id()

        if urun_id is None:

            QMessageBox.warning(
                self,
                "Uyarı",
                "Lütfen bir ürün seçiniz."
            )

            return

        cevap = QMessageBox.question(
            self,
            "Silme Onayı",
            "Bu ürünü silmek istediğinizden emin misiniz?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if cevap == QMessageBox.Yes:

            self.veritabani.sil(urun_id)

            self.urunleri_listele()
            self.form_temizle()

            QMessageBox.information(
                self,
                "Başarılı",
                "Ürün silindi."
            )


# ==========================
# 3. ANA PENCERE SINIFI
# ==========================

class AnaPencere(QWidget):

    def __init__(self):

        super().__init__()

        self.veritabani = Veritabani()

        self.setWindowTitle(
            "Tarif ve Mutfak Stok Takip Sistemi"
        )

        self.resize(1000, 650)

        menu = QWidget()
        menu.setFixedWidth(230)

        menu.setStyleSheet(
            "background-color: #29483c;"
        )

        menu_layout = QVBoxLayout()

        baslik = QLabel("Mutfak Asistanı")

        baslik.setStyleSheet(
            "color: white; font-size: 22px;"
        )

        menu_layout.addWidget(baslik)

        ana_buton = QPushButton("Ana Sayfa")
        stok_buton = QPushButton("Stok Yönetimi")
        tarif_buton = QPushButton("Tarif Yönetimi")
        eksik_buton = QPushButton("Eksik Malzeme")

        for buton in [
            ana_buton,
            stok_buton,
            tarif_buton,
            eksik_buton
        ]:

            buton.setStyleSheet(BUTON_STILI)

            menu_layout.addWidget(buton)

        menu_layout.addStretch()

        menu.setLayout(menu_layout)

        self.ekranlar = QStackedWidget()

        ana_sayfa = self.ekran_olustur(
            "Ana Sayfa",
            "Mutfak yönetim sistemine hoş geldiniz."
        )

        self.stok_sayfasi = StokYonetimi(
            self.veritabani
        )

        tarif_sayfasi = TarifYonetimi(
    self.veritabani
        )

        eksik_sayfasi = self.ekran_olustur(
            "Eksik Malzeme",
            "Buradan eksik malzemeleri hesaplayabilirsiniz."
        )

        self.ekranlar.addWidget(ana_sayfa)
        self.ekranlar.addWidget(self.stok_sayfasi)
        self.ekranlar.addWidget(tarif_sayfasi)
        self.ekranlar.addWidget(eksik_sayfasi)

        ana_buton.clicked.connect(
            lambda: self.ekranlar.setCurrentIndex(0)
        )

        stok_buton.clicked.connect(
            lambda: self.ekranlar.setCurrentIndex(1)
        )

        tarif_buton.clicked.connect(
            lambda: self.ekranlar.setCurrentIndex(2)
        )

        eksik_buton.clicked.connect(
            lambda: self.ekranlar.setCurrentIndex(3)
        )

        ana_layout = QHBoxLayout()

        ana_layout.addWidget(menu)
        ana_layout.addWidget(self.ekranlar)

        self.setLayout(ana_layout)

    def ekran_olustur(self, baslik_metni, aciklama):

        sayfa = QWidget()
        layout = QVBoxLayout()

        baslik = QLabel(baslik_metni)

        baslik.setStyleSheet(
            "font-size: 28px; color: #29483c;"
        )

        bilgi = QLabel(aciklama)

        bilgi.setStyleSheet("font-size: 16px;")

        layout.addWidget(baslik)
        layout.addWidget(bilgi)
        layout.addStretch()

        sayfa.setLayout(layout)

        return sayfa

    def closeEvent(self, event):

        self.veritabani.kapat()

        event.accept()


# ==========================
# PROGRAMI BASLATMA
# ==========================

if __name__ == "__main__":

    app = QApplication([])

    pencere = AnaPencere()

    pencere.show()

    app.exec_()
