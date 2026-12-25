from pathlib import Path
from PyQt5 import uic
from PyQt5.QtCore import Qt, QEvent
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow,
    QTableWidgetItem, QHeaderView,
    QAbstractItemView, QMessageBox, QWidget, QLabel,
    QVBoxLayout, QHBoxLayout, QProgressBar, QScrollArea
)

from main import Veritabani


class AnaPencere(QMainWindow):

    def __init__(self):
        super().__init__()

        yol = Path(__file__).resolve().parent / "mutfak.ui"

        uic.loadUi(str(yol), self)

        # Veritabani baglantisi
        self.veritabani = Veritabani()

        self.stackedWidget.setCurrentIndex(0)

        # Menu butonlari

        self.btnAnaSayfa.clicked.connect(
            lambda: self.stackedWidget.setCurrentWidget(self.pageAnaSayfa)
        )

        self.btnStok.clicked.connect(
            lambda: self.stackedWidget.setCurrentWidget(self.pageStok)
        )

        self.btnTarifler.clicked.connect(
            lambda: self.stackedWidget.setCurrentWidget(self.pageTarifler)
        )

        self.btnEksik.clicked.connect(
            self.eksik_sayfasini_ac
        )

        self.btnAlisveris.clicked.connect(
            self.alisveris_sayfasini_ac
        )

        self.btnIstatistik.clicked.connect(
            self.istatistik_sayfasini_ac
        )

        # Stok tablosunun ayarlari

        self.tblUrunler.setColumnCount(7)

        self.tblUrunler.setHorizontalHeaderLabels([
            "ID", "Ürün", "Kategori", "Miktar", "Birim", "Minimum", "Durum"
        ])

        self.tblUrunler.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tblUrunler.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self.tblUrunler.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.tblUrunler.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        # Stok butonlarinin baglantilari

        self.btnUrunEkle.clicked.connect(
            self.urun_ekle
        )

        self.btnUrunGuncelle.clicked.connect(
            self.urun_guncelle
        )

        self.btnUrunSil.clicked.connect(
            self.urun_sil
        )

        self.btnUrunTemizle.clicked.connect(
            self.form_temizle
        )

        self.tblUrunler.cellClicked.connect(
            self.urun_sec
        )

        # Urun arama baglantisi

        self.txtUrunAra.textChanged.connect(
            self.urun_ara
        )

        self.cmbKategoriFiltre.addItem("Tüm Kategoriler", None)
        for i in range(self.cmbKategori.count()):
            kategori = self.cmbKategori.itemText(i)
            self.cmbKategoriFiltre.addItem(kategori, kategori)
        self.cmbKategoriFiltre.currentIndexChanged.connect(self.urun_ara)
        self.chkKritik.stateChanged.connect(self.urun_ara)
        self.urunleri_listele()
        self.tarif_sistemini_hazirla()
        self.eksik_sistemini_hazirla()
        self.alisveris_sistemini_hazirla()
        self.istatistik_sistemini_hazirla()
        self.tasarimi_hazirla()

    # Urunleri listeleme

    def urunleri_listele(self):

        urunler = self.veritabani.listele()
        kritik_sayi = 0
        for urun in urunler:
            kategori = urun[2]
            if self.cmbKategoriFiltre.findData(kategori) == -1:
                self.cmbKategoriFiltre.addItem(kategori, kategori)

        self.tblUrunler.setRowCount(0)

        for urun in urunler:

            satir = self.tblUrunler.rowCount()

            self.tblUrunler.insertRow(satir)

            kritik = urun[3] <= urun[5]
            kritik_sayi += int(kritik)
            for sutun, bilgi in enumerate((*urun, "Kritik" if kritik else "Yeterli")):

                self.tblUrunler.setItem(
                    satir,
                    sutun,
                    QTableWidgetItem(str(bilgi))
                )

            self.tblUrunler.item(satir, 6).setForeground(QColor("#ff9090" if kritik else "#b5ef43"))
        self.lblKritikStok.setText(f"Kritik stok: {kritik_sayi} ürün")
        self.lblStokSayi.setText(str(len(urunler)))

        self.urun_ara()
        if hasattr(self, "eksik_sonuclar"):
            self.eksik_sonucu_temizle()

    # Urun ekleme

    def urun_ekle(self):

        ad = self.txtUrunAdi.text().strip()
        kategori = self.cmbKategori.currentText()
        miktar = self.spnMiktar.value()
        birim = self.cmbBirim.currentText()

        if not ad:
            self.uyari_goster("Uyarı",
                "Lütfen ürün adını giriniz."
            )
            return

        if miktar <= 0:
            self.uyari_goster("Uyarı",
                "Miktar sıfırdan büyük olmalıdır."
            )
            return

        self.veritabani.ekle(
            ad, kategori, miktar, birim, self.spnMinimumStok.value()
        )

        self.urunleri_listele()
        self.form_temizle()

        self.bilgi_goster("Başarılı",
            "Ürün başarıyla kaydedildi."
        )

    # Tablodan urun secme

    def urun_sec(self, satir, sutun):

        self.txtUrunAdi.setText(
            self.tblUrunler.item(satir, 1).text()
        )

        self.cmbKategori.setCurrentText(
            self.tblUrunler.item(satir, 2).text()
        )

        self.spnMiktar.setValue(
            float(self.tblUrunler.item(satir, 3).text())
        )

        self.cmbBirim.setCurrentText(
            self.tblUrunler.item(satir, 4).text()
        )

        self.spnMinimumStok.setValue(float(self.tblUrunler.item(satir, 5).text()))

    # Urun guncelleme

    def urun_guncelle(self):

        secilenler = (
            self.tblUrunler.selectionModel().selectedRows()
        )

        if not secilenler:
            self.uyari_goster("Uyarı",
                "Lütfen güncellenecek ürünü seçiniz."
            )
            return

        satir = secilenler[0].row()

        urun_id = int(
            self.tblUrunler.item(satir, 0).text()
        )

        ad = self.txtUrunAdi.text().strip()
        kategori = self.cmbKategori.currentText()
        miktar = self.spnMiktar.value()
        birim = self.cmbBirim.currentText()

        if not ad or miktar <= 0:
            self.uyari_goster("Uyarı",
                "Ürün adı ve miktarı geçerli olmalıdır."
            )
            return

        self.veritabani.guncelle(
            urun_id, ad, kategori, miktar, birim, self.spnMinimumStok.value()
        )

        self.urunleri_listele()
        self.form_temizle()

        self.bilgi_goster("Başarılı",
            "Ürün başarıyla güncellendi."
        )

    # Urun silme

    def urun_sil(self):

        secilenler = (
            self.tblUrunler.selectionModel().selectedRows()
        )

        if not secilenler:
            self.uyari_goster("Uyarı",
                "Lütfen silinecek ürünü seçiniz."
            )
            return

        satir = secilenler[0].row()

        urun_id = int(
            self.tblUrunler.item(satir, 0).text()
        )

        urun_adi = self.tblUrunler.item(satir, 1).text()

        cevap = self.onay_goster("Silme Onayı",
            f"{urun_adi} adlı ürünü silmek istediğinizden emin misiniz?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if cevap == QMessageBox.Yes:

            self.veritabani.sil(urun_id)

            self.urunleri_listele()
            self.form_temizle()

            self.bilgi_goster("Başarılı",
                "Ürün başarıyla silindi."
            )

    # Urun arama

    def urun_ara(self):
        aranan = self.ad_duzenle(self.txtUrunAra.text())
        kategori = self.cmbKategoriFiltre.currentData()
        sadece_kritik = self.chkKritik.isChecked()
        self.form_temizle()
        for satir in range(self.tblUrunler.rowCount()):
            ad = self.ad_duzenle(self.tblUrunler.item(satir, 1).text())
            urun_kategori = self.tblUrunler.item(satir, 2).text()
            kritik = self.tblUrunler.item(satir, 6).text() == "Kritik"
            uygun = (aranan in ad and (kategori is None or kategori == urun_kategori)
                     and (not sadece_kritik or kritik))
            self.tblUrunler.setRowHidden(satir, not uygun)

    # Form temizleme

    def form_temizle(self):

        self.txtUrunAdi.clear()
        self.cmbKategori.setCurrentIndex(0)
        self.spnMiktar.setValue(0)
        self.spnMinimumStok.setValue(0)
        self.cmbBirim.setCurrentIndex(0)
        self.tblUrunler.clearSelection()
    def tarif_sistemini_hazirla(self):
        self.secilen_tarif = None

        for tablo, basliklar in [
            (self.tblMalzemeler, ["Malzeme", "Miktar", "Birim"]),
            (self.tblTarifler, ["ID", "Tarif Adı"])
        ]:
            tablo.setColumnCount(len(basliklar))
            tablo.setHorizontalHeaderLabels(basliklar)
            tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
            tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
            tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
            tablo.setSelectionMode(QAbstractItemView.SingleSelection)

        self.btnMalzemeEkle.clicked.connect(self.malzeme_ekle)
        self.btnMalzemeSil.clicked.connect(self.malzeme_sil)
        self.btnTarifKaydet.clicked.connect(self.tarif_kaydet)
        self.btnTarifGuncelle.clicked.connect(self.tarif_guncelle)
        self.btnTarifSil.clicked.connect(self.tarif_sil)
        self.btnTarifTemizle.clicked.connect(self.tarif_form_temizle)
        self.tblTarifler.cellClicked.connect(self.tarif_sec)

        self.tarifleri_listele()
        self.tarif_form_temizle()
    # MALZEME EKLEME

    def malzeme_ekle(self):

        ad = self.txtMalzemeAdi.text().strip()

        if not ad or self.spnMalzemeMiktar.value() <= 0:

            self.uyari_goster("Uyarı",
                "Malzeme adı ve pozitif miktar giriniz."
            )

            return

        satir = self.tblMalzemeler.rowCount()

        self.tblMalzemeler.insertRow(satir)

        bilgiler = [
            ad,
            str(self.spnMalzemeMiktar.value()),
            self.cmbMalzemeBirim.currentText()
        ]

        for sutun, bilgi in enumerate(bilgiler):

            self.tblMalzemeler.setItem(
                satir, sutun,
                QTableWidgetItem(bilgi)
            )

        self.txtMalzemeAdi.clear()
        self.spnMalzemeMiktar.setValue(0)

    # MALZEME SILME

    def malzeme_sil(self):

        secilenler = (
            self.tblMalzemeler.selectionModel()
            .selectedRows()
        )

        if secilenler:

            self.tblMalzemeler.removeRow(
                secilenler[0].row()
            )

    # MALZEMELERI LISTEYE ALMA

    def malzemeleri_al(self):

        malzemeler = []

        for satir in range(
            self.tblMalzemeler.rowCount()
        ):

            malzeme = {
                "ad": self.tblMalzemeler.item(
                    satir, 0
                ).text(),

                "miktar": float(
                    self.tblMalzemeler.item(
                        satir, 1
                    ).text()
                ),

                "birim": self.tblMalzemeler.item(
                    satir, 2
                ).text()
            }

            malzemeler.append(malzeme)

        return malzemeler

    # TARIF KAYDETME

    def tarif_kaydet(self):

        ad = self.txtTarifAdi.text().strip()
        malzemeler = self.malzemeleri_al()

        if not ad or not malzemeler:
            self.uyari_goster(
                "Uyarı",
                "Yemek adı ve malzeme ekleyiniz."
            )
            return

        son_tarif = self.veritabani.tarifler.find_one(
            sort=[("id", -1)]
        )

        yeni_id = son_tarif["id"] + 1 if son_tarif else 1

        tarif = {
            "id": yeni_id,
            "ad": ad,
            "malzemeler": malzemeler,
            "hazirlanis": self.txtHazirlanis.toPlainText()
        }

        self.veritabani.tarifler.insert_one(tarif)

        self.tarifleri_listele()
        self.tarif_form_temizle()

        self.bilgi_goster(
            "Başarılı",
            "Tarif kaydedildi."
        )
    # TARIFLERI LISTELEME
    def tarifleri_listele(self):

        self.tblTarifler.setRowCount(0)

        tarifler = self.veritabani.tarifler.find().sort("id", 1)

        for tarif in tarifler:

            satir = self.tblTarifler.rowCount()

            self.tblTarifler.insertRow(satir)

            self.tblTarifler.setItem(
                satir, 0,
                QTableWidgetItem(str(tarif["id"]))
            )

            self.tblTarifler.setItem(
                satir, 1,
                QTableWidgetItem(tarif["ad"])
            )

        self.lblTarifSayi.setText(
            str(self.veritabani.tarifler.count_documents({}))
        )

        if hasattr(self, "eksik_sonuclar"):
            self.eksik_tarifleri_yukle()

    # TARIF SECME
    def tarif_sec(self, satir, sutun):

        self.secilen_tarif = int(
            self.tblTarifler.item(satir, 0).text()
        )

        tarif = self.veritabani.tarifler.find_one(
            {"id": self.secilen_tarif}
        )

        if tarif is None:
            return

        self.txtTarifAdi.setText(tarif["ad"])

        self.txtHazirlanis.setPlainText(
            tarif.get("hazirlanis", "") or ""
        )

        self.tblMalzemeler.setRowCount(0)

        for malzeme in tarif["malzemeler"]:

            satir = self.tblMalzemeler.rowCount()

            self.tblMalzemeler.insertRow(satir)

            bilgiler = [
                malzeme["ad"],
                str(malzeme["miktar"]),
                malzeme["birim"]
            ]

            for sutun, bilgi in enumerate(bilgiler):

                self.tblMalzemeler.setItem(
                    satir, sutun,
                    QTableWidgetItem(bilgi)
                )

    # TARIF GUNCELLEME
    def tarif_guncelle(self):

        if self.secilen_tarif is None:
            self.uyari_goster(
                "Uyarı",
                "Önce bir tarif seçiniz."
            )
            return

        ad = self.txtTarifAdi.text().strip()
        malzemeler = self.malzemeleri_al()

        if not ad or not malzemeler:
            self.uyari_goster(
                "Uyarı",
                "Yemek adı ve malzeme boş olamaz."
            )
            return

        self.veritabani.tarifler.update_one(
            {"id": self.secilen_tarif},
            {
                "$set": {
                    "ad": ad,
                    "malzemeler": malzemeler,
                    "hazirlanis": self.txtHazirlanis.toPlainText()
                }
            }
        )

        self.tarifleri_listele()
        self.tarif_form_temizle()

        self.bilgi_goster(
            "Başarılı",
            "Tarif güncellendi."
        )

    # TARIF SILME

    def tarif_sil(self):
        if self.secilen_tarif is None:
            self.uyari_goster("Uyarı", "Önce bir tarif seçiniz.")
            return

        cevap = self.onay_goster(
            "Silme Onayı",
            "Tarifi silmek istediğinizden emin misiniz?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if cevap == QMessageBox.Yes:
            self.veritabani.tarifler.delete_one({"id": self.secilen_tarif})
            self.tarifleri_listele()
            self.tarif_form_temizle()
            self.bilgi_goster("Başarılı", "Tarif silindi.")

    def tarif_form_temizle(self):

        self.txtTarifAdi.clear()
        self.txtMalzemeAdi.clear()
        self.txtHazirlanis.clear()
        self.tblMalzemeler.setRowCount(0)
        self.spnMalzemeMiktar.setValue(0)
        self.cmbMalzemeBirim.setCurrentIndex(0)
        self.tblTarifler.clearSelection()
        self.secilen_tarif = None

    # EKSIK MALZEME SISTEMI

    def eksik_sistemini_hazirla(self):
        self.eksik_sonuclar = []
        tablo = self.tblEksikMalzemeler
        tablo.setColumnCount(5)
        tablo.setHorizontalHeaderLabels(["Malzeme", "Gerekli", "Mevcut", "Eksik", "Birim"])
        tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.btnEksikKontrol.clicked.connect(self.eksik_kontrol)
        self.cmbTarifSec.currentIndexChanged.connect(self.eksik_sonucu_temizle)
        self.eksik_tarifleri_yukle()

    def eksik_sonucu_temizle(self):
        self.eksik_sonuclar = []
        self.tblEksikMalzemeler.setRowCount(0)
        self.lblEksikSonuc.setText("Henüz kontrol yapılmadı.")
        self.lblEksikSayi.setText("0")
        # Yeni kontrol yapilana kadar aktarim kapali.
        self.btnAlisveriseEkle.setEnabled(False)

    def eksik_tarifleri_yukle(self):
        secim = self.cmbTarifSec.currentData()
        tarifler = self.veritabani.tarifler.find(
            {}, {"_id": 0, "id": 1, "ad": 1}
        ).sort("ad", 1)

        self.cmbTarifSec.blockSignals(True)
        self.cmbTarifSec.clear()
        self.cmbTarifSec.addItem("Tarif seçiniz", None)
        for tarif in tarifler:
            self.cmbTarifSec.addItem(tarif["ad"], tarif["id"])
        indeks = self.cmbTarifSec.findData(secim)
        self.cmbTarifSec.setCurrentIndex(max(0, indeks))
        self.cmbTarifSec.blockSignals(False)
        self.eksik_sonucu_temizle()

    def eksik_sayfasini_ac(self):
        self.eksik_tarifleri_yukle()
        self.stackedWidget.setCurrentWidget(self.pageEksik)

    @staticmethod
    def ad_duzenle(ad):
        return " ".join(ad.replace("I", "ı").replace("İ", "i").casefold().split())

    @staticmethod
    def birim_bilgisi(birim):
        birimler = {
            "kg": ("kutle", 1000), "gram": ("kutle", 1),
            "litre": ("hacim", 1000), "ml": ("hacim", 1),
            "adet": ("adet", 1)
        }
        anahtar = birim.strip().casefold()
        return birimler.get(anahtar, (anahtar, 1))

    @classmethod
    def eksikleri_hesapla(cls, malzemeler, urunler):
        stok = {}
        for _, ad, _, miktar, birim, _ in urunler:
            tur, katsayi = cls.birim_bilgisi(birim)
            anahtar = (cls.ad_duzenle(ad), tur)
            stok[anahtar] = stok.get(anahtar, 0) + float(miktar) * katsayi

        gerekenler = {}
        for malzeme in malzemeler:
            ad, birim = malzeme["ad"], malzeme["birim"]
            tur, katsayi = cls.birim_bilgisi(birim)
            anahtar = (cls.ad_duzenle(ad), tur)
            if anahtar not in gerekenler:
                gerekenler[anahtar] = [ad, birim, katsayi, 0]
            gerekenler[anahtar][3] += float(malzeme["miktar"]) * katsayi

        sonuclar = []
        for anahtar, (ad, birim, katsayi, gerekli) in gerekenler.items():
            mevcut = stok.get(anahtar, 0)
            eksik = max(0, gerekli - mevcut)
            sonuclar.append((ad, round(gerekli / katsayi, 8),
                             round(mevcut / katsayi, 8),
                             round(eksik / katsayi, 8), birim))
        return sonuclar

    def eksik_kontrol(self):
        self.eksik_sonucu_temizle()
        tarif_id = self.cmbTarifSec.currentData()
        if tarif_id is None:
            self.uyari_goster("Uyarı", "Lütfen bir tarif seçiniz.")
            return

        tarif = self.veritabani.tarifler.find_one({"id": tarif_id})
        if tarif is None:
            self.eksik_tarifleri_yukle()
            return

        sonuclar = self.eksikleri_hesapla(
            tarif.get("malzemeler", []), self.veritabani.listele()
        )
        self.eksik_sonuclar = [sonuc for sonuc in sonuclar if sonuc[3] > 0]

        for sonuc in sonuclar:
            satir = self.tblEksikMalzemeler.rowCount()
            self.tblEksikMalzemeler.insertRow(satir)
            for sutun, bilgi in enumerate(sonuc):
                metin = (f"{bilgi:.8f}".rstrip("0").rstrip(".")
                         if isinstance(bilgi, float) else str(bilgi))
                self.tblEksikMalzemeler.setItem(
                    satir, sutun, QTableWidgetItem(metin)
                )

        self.btnAlisveriseEkle.setEnabled(bool(self.eksik_sonuclar))
        sayi = len(self.eksik_sonuclar)
        self.lblEksikSayi.setText(str(sayi))
        self.lblEksikSonuc.setText(
            f"{sayi} çeşit malzeme eksik." if sayi else "Tüm malzemeler yeterli!"
        )

    def alisveris_sistemini_hazirla(self):
        tablo = self.tblAlisveris
        tablo.setColumnCount(4)
        tablo.setHorizontalHeaderLabels(["Malzeme", "Miktar", "Birim", "Durum"])
        tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tablo.setSelectionBehavior(QAbstractItemView.SelectRows)
        tablo.setSelectionMode(QAbstractItemView.SingleSelection)
        self.btnAlisveriseEkle.clicked.connect(self.alisverise_ekle)
        self.btnAlindi.clicked.connect(self.alisveris_alindi)
        self.btnAlisverisSil.clicked.connect(self.alisveris_sil)
        self.btnListeTemizle.clicked.connect(self.alisveris_temizle)
        self.alisverisi_listele()

    def alisveris_sayfasini_ac(self):
        self.alisverisi_listele()
        self.stackedWidget.setCurrentWidget(self.pageAlisveris)

    def alisverisi_listele(self):
        kayitlar = self.veritabani.alisveris.find().sort("id", 1)
        self.alisveris_idleri = []
        self.tblAlisveris.setRowCount(0)

        for kayit in kayitlar:
            satir = self.tblAlisveris.rowCount()
            self.tblAlisveris.insertRow(satir)
            self.alisveris_idleri.append(kayit["id"])
            miktar = f"{kayit['miktar']:.8f}".rstrip("0").rstrip(".")
            bilgiler = [kayit["ad"], miktar, kayit["birim"], kayit["durum"]]
            for sutun, bilgi in enumerate(bilgiler):
                self.tblAlisveris.setItem(
                    satir, sutun, QTableWidgetItem(str(bilgi))
                )

    def alisverise_ekle(self):
        if not self.eksik_sonuclar:
            return

        for ad, _, _, eksik, birim in self.eksik_sonuclar:
            tur, katsayi = self.birim_bilgisi(birim)
            eslesen = None

            bekleyenler = self.veritabani.alisveris.find({"durum": "Alınacak"})
            for kayit in bekleyenler:
                eski_tur, eski_katsayi = self.birim_bilgisi(kayit["birim"])
                if (self.ad_duzenle(ad) == self.ad_duzenle(kayit["ad"])
                        and tur == eski_tur):
                    eslesen = (kayit, eski_katsayi)
                    break

            if eslesen is None:
                son_kayit = self.veritabani.alisveris.find_one(sort=[("id", -1)])
                yeni_id = son_kayit["id"] + 1 if son_kayit and "id" in son_kayit else 1
                self.veritabani.alisveris.insert_one({
                    "id": yeni_id,
                    "ad": ad,
                    "miktar": float(eksik),
                    "birim": birim,
                    "durum": "Alınacak"
                })
            else:
                kayit, eski_katsayi = eslesen
                miktar = max(
                    float(kayit["miktar"]),
                    round(float(eksik) * katsayi / eski_katsayi, 8)
                )
                self.veritabani.alisveris.update_one(
                    {"id": kayit["id"]}, {"$set": {"miktar": miktar}}
                )

        self.alisverisi_listele()
        self.bilgi_goster(
            "Başarılı", "Eksik malzemeler alışveriş listesine aktarıldı."
        )
        self.alisveris_sayfasini_ac()

    def alisveris_secili_id(self):
        secilen = self.tblAlisveris.selectionModel().selectedRows()
        if not secilen:
            self.uyari_goster("Uyarı", "Lütfen bir malzeme seçiniz.")
            return None
        return self.alisveris_idleri[secilen[0].row()]

    def alisveris_alindi(self):
        kayit_id = self.alisveris_secili_id()
        if kayit_id is None:
            return
        self.veritabani.alisveris.update_one(
            {"id": kayit_id}, {"$set": {"durum": "Alındı"}}
        )
        self.alisverisi_listele()

    def alisveris_sil(self):
        kayit_id = self.alisveris_secili_id()
        if kayit_id is None:
            return
        cevap = self.onay_goster(
            "Silme Onayı", "Seçili malzeme silinsin mi?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if cevap == QMessageBox.Yes:
            self.veritabani.alisveris.delete_one({"id": kayit_id})
            self.alisverisi_listele()

    def alisveris_temizle(self):
        if not self.alisveris_idleri:
            return
        cevap = self.onay_goster(
            "Silme Onayı", "Tüm alışveriş listesi silinsin mi?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if cevap == QMessageBox.Yes:
            self.veritabani.alisveris.delete_many({})
            self.alisverisi_listele()

    def istatistik_sistemini_hazirla(self):
        self.grafik_layout = QVBoxLayout(self.frameGrafik)
        self.grafik_layout.setContentsMargins(4, 4, 4, 4)
        self.grafik_layout.setSpacing(4)
        self.grafik_scroll = QScrollArea(self.frameGrafik)
        self.grafik_scroll.setWidgetResizable(True)
        self.grafik_layout.addWidget(self.grafik_scroll)
        self.btnIstatistikYenile.clicked.connect(self.istatistikleri_yenile)
        self.istatistikleri_yenile()

    def istatistik_sayfasini_ac(self):
        self.istatistikleri_yenile()
        self.stackedWidget.setCurrentWidget(self.pageIstatistik)

    def istatistikleri_yenile(self):
        self.lblToplamUrunSayi.setText(
            str(self.veritabani.urunler.count_documents({}))
        )
        self.lblToplamTarifSayi.setText(
            str(self.veritabani.tarifler.count_documents({}))
        )
        self.lblAlinacakSayi.setText(
            str(self.veritabani.alisveris.count_documents({"durum": "Alınacak"}))
        )
        self.lblAlinanSayi.setText(
            str(self.veritabani.alisveris.count_documents({"durum": "Alındı"}))
        )

        kategoriler = list(self.veritabani.urunler.aggregate([
            {"$group": {"_id": "$kategori", "sayi": {"$sum": 1}}},
            {"$sort": {"sayi": -1, "_id": 1}}
        ]))

        panel = QWidget()
        panel.setStyleSheet("background-color: #2b2239; color: #eee7f7;")
        duzen = QVBoxLayout(panel)
        duzen.setContentsMargins(6, 6, 6, 6)

        if not kategoriler:
            duzen.addWidget(QLabel("Henüz stok kaydı yok."))
        else:
            en_buyuk = max(kayit["sayi"] for kayit in kategoriler)
            for kayit in kategoriler:
                kategori, sayi = kayit.get("_id", "Diğer"), kayit["sayi"]
                satir = QHBoxLayout()
                etiket = QLabel(str(kategori))
                etiket.setMinimumWidth(110)
                cubuk = QProgressBar()
                cubuk.setRange(0, en_buyuk)
                cubuk.setValue(sayi)
                cubuk.setTextVisible(False)
                cubuk.setStyleSheet(
                    'QProgressBar {border: 1px solid #66547d; border-radius: 4px; '
                    'background: #382653; color: #eee7f7; text-align: center;} '
                    'QProgressBar::chunk {background: #b5ef43; border-radius: 3px;}'
                )
                satir.addWidget(etiket)
                satir.addWidget(cubuk, 1)
                sayi_etiketi = QLabel(str(sayi))
                sayi_etiketi.setFixedWidth(30)
                satir.addWidget(sayi_etiketi)
                duzen.addLayout(satir)

        duzen.addStretch()
        self.grafik_scroll.setWidget(panel)

    def tasarimi_hazirla(self):
        self.menu_butonlari = [self.btnAnaSayfa, self.btnStok, self.btnTarifler,
                              self.btnEksik, self.btnAlisveris, self.btnIstatistik]
        self.btnHizliStok.clicked.connect(self.btnStok.click)
        self.btnHizliTarif.clicked.connect(self.btnTarifler.click)
        self.btnHizliAlisveris.clicked.connect(self.btnAlisveris.click)
        self.stackedWidget.currentChanged.connect(self.menu_guncelle)
        self.menu_guncelle(self.stackedWidget.currentIndex())
        self.kart_hedefleri = {self.kartStok: self.btnStok,
                              self.kartTarif: self.btnTarifler,
                              self.kartEksik: self.btnEksik}
        for kart in self.kart_hedefleri:
            kart.setCursor(Qt.PointingHandCursor)
            kart.installEventFilter(self)
            for etiket in kart.findChildren(QLabel):
                etiket.setAttribute(Qt.WA_TransparentForMouseEvents)

    def menu_guncelle(self, indeks):
        for i, buton in enumerate(self.menu_butonlari):
            buton.setChecked(i == indeks)

    def eventFilter(self, nesne, olay):
        if olay.type() == QEvent.MouseButtonRelease and olay.button() == Qt.LeftButton:
            hedef = getattr(self, 'kart_hedefleri', {}).get(nesne)
            if hedef is not None:
                hedef.click()
                return True
        return super().eventFilter(nesne, olay)

    # Evangelion temali ortak mesaj pencereleri
    def mesaj_goster(self, simge, baslik, metin, butonlar, varsayilan):
        mesaj = QMessageBox(self)
        mesaj.setIcon(simge)
        mesaj.setWindowTitle(baslik)
        mesaj.setTextFormat(Qt.PlainText)
        mesaj.setText(metin)
        mesaj.setStandardButtons(butonlar)
        mesaj.setDefaultButton(varsayilan)
        mesaj.setStyleSheet("""
            QMessageBox { background-color: #201b2c; color: #eee7f7; }
            QMessageBox QLabel { background-color: transparent; color: #eee7f7; font-size: 14px; }
            QMessageBox QPushButton { background-color: #7952ad; color: #ffffff;
                border: 1px solid #a47af4; border-radius: 6px;
                min-width: 85px; min-height: 30px; padding: 4px 12px; }
            QMessageBox QPushButton:hover { background-color: #906bc0; }
            QMessageBox QPushButton:focus { border: 2px solid #b5ef43; }
        """)
        for buton, yazi in [(QMessageBox.Yes, "Evet"),
                            (QMessageBox.No, "Hayır"),
                            (QMessageBox.Ok, "Tamam")]:
            dugme = mesaj.button(buton)
            if dugme is not None:
                dugme.setText(yazi)
        if mesaj.button(QMessageBox.No) is not None:
            mesaj.setEscapeButton(QMessageBox.No)
        return mesaj.exec_()

    def uyari_goster(self, baslik, metin):
        return self.mesaj_goster(QMessageBox.Warning, baslik, metin,
                                 QMessageBox.Ok, QMessageBox.Ok)

    def bilgi_goster(self, baslik, metin):
        return self.mesaj_goster(QMessageBox.Information, baslik, metin,
                                 QMessageBox.Ok, QMessageBox.Ok)

    def onay_goster(self, baslik, metin, butonlar, varsayilan):
        return self.mesaj_goster(QMessageBox.Question, baslik, metin,
                                 butonlar, varsayilan)

    # Veritabanini kapatma

    def closeEvent(self, event):

        self.veritabani.kapat()
        event.accept()


if __name__ == "__main__":
    app = QApplication([])
    pencere = AnaPencere()
    pencere.showMaximized()
    app.exec_()
