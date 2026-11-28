import json
from pathlib import Path
from PyQt5 import uic
from PyQt5.QtWidgets import (
    QApplication, QMainWindow,
    QTableWidgetItem, QHeaderView,
    QAbstractItemView, QMessageBox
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
            lambda: self.stackedWidget.setCurrentWidget(self.pageEksik)
        )

        self.btnAlisveris.clicked.connect(
            lambda: self.stackedWidget.setCurrentWidget(self.pageAlisveris)
        )

        self.btnIstatistik.clicked.connect(
            lambda: self.stackedWidget.setCurrentWidget(self.pageIstatistik)
        )

        # Stok tablosunun ayarlari

        self.tblUrunler.setColumnCount(5)

        self.tblUrunler.setHorizontalHeaderLabels([
            "ID", "Ürün", "Kategori", "Miktar", "Birim"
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

        self.urunleri_listele()
        self.tarif_sistemini_hazirla()

    # Urunleri listeleme

    def urunleri_listele(self):

        urunler = self.veritabani.listele()

        self.tblUrunler.setRowCount(0)

        for urun in urunler:

            satir = self.tblUrunler.rowCount()

            self.tblUrunler.insertRow(satir)

            for sutun, bilgi in enumerate(urun):

                self.tblUrunler.setItem(
                    satir,
                    sutun,
                    QTableWidgetItem(str(bilgi))
                )

        self.lblStokSayi.setText(str(len(urunler)))

        self.urun_ara()

    # Urun ekleme

    def urun_ekle(self):

        ad = self.txtUrunAdi.text().strip()
        kategori = self.cmbKategori.currentText()
        miktar = self.spnMiktar.value()
        birim = self.cmbBirim.currentText()

        if not ad:
            QMessageBox.warning(
                self, "Uyarı",
                "Lütfen ürün adını giriniz."
            )
            return

        if miktar <= 0:
            QMessageBox.warning(
                self, "Uyarı",
                "Miktar sıfırdan büyük olmalıdır."
            )
            return

        self.veritabani.ekle(
            ad, kategori, miktar, birim
        )

        self.urunleri_listele()
        self.form_temizle()

        QMessageBox.information(
            self, "Başarılı",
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

    # Urun guncelleme

    def urun_guncelle(self):

        secilenler = (
            self.tblUrunler.selectionModel().selectedRows()
        )

        if not secilenler:
            QMessageBox.warning(
                self, "Uyarı",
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
            QMessageBox.warning(
                self, "Uyarı",
                "Ürün adı ve miktarı geçerli olmalıdır."
            )
            return

        self.veritabani.guncelle(
            urun_id, ad, kategori, miktar, birim
        )

        self.urunleri_listele()
        self.form_temizle()

        QMessageBox.information(
            self, "Başarılı",
            "Ürün başarıyla güncellendi."
        )

    # Urun silme

    def urun_sil(self):

        secilenler = (
            self.tblUrunler.selectionModel().selectedRows()
        )

        if not secilenler:
            QMessageBox.warning(
                self, "Uyarı",
                "Lütfen silinecek ürünü seçiniz."
            )
            return

        satir = secilenler[0].row()

        urun_id = int(
            self.tblUrunler.item(satir, 0).text()
        )

        urun_adi = self.tblUrunler.item(satir, 1).text()

        cevap = QMessageBox.question(
            self,
            "Silme Onayı",
            f"{urun_adi} adlı ürünü silmek istediğinizden emin misiniz?",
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
                "Ürün başarıyla silindi."
            )

    # Urun arama

    def urun_ara(self):

        aranan = self.txtUrunAra.text().strip().casefold()

        self.form_temizle()

        for satir in range(self.tblUrunler.rowCount()):

            urun_adi = self.tblUrunler.item(
                satir, 1
            ).text().casefold()

            if aranan in urun_adi:

                self.tblUrunler.setRowHidden(
                    satir, False
                )

            else:

                self.tblUrunler.setRowHidden(
                    satir, True
                )

    # Form temizleme

    def form_temizle(self):

        self.txtUrunAdi.clear()
        self.cmbKategori.setCurrentIndex(0)
        self.spnMiktar.setValue(0)
        self.cmbBirim.setCurrentIndex(0)
        self.tblUrunler.clearSelection()

    def tarif_sistemini_hazirla(self):
        self.secilen_tarif = None
        self.veritabani.cursor.execute("""
            CREATE TABLE IF NOT EXISTS tarifler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT NOT NULL,
                malzemeler TEXT NOT NULL,
                hazirlanis TEXT
            )
        """)
        self.veritabani.baglanti.commit()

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

            QMessageBox.warning(
                self, "Uyarı",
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

            QMessageBox.warning(
                self, "Uyarı",
                "Yemek adı ve malzeme ekleyiniz."
            )

            return

        self.veritabani.cursor.execute("""
            INSERT INTO tarifler
            (ad, malzemeler, hazirlanis)
            VALUES (?, ?, ?)
        """, (
            ad,
            json.dumps(
                malzemeler, ensure_ascii=False
            ),
            self.txtHazirlanis.toPlainText()
        ))

        self.veritabani.baglanti.commit()

        self.tarifleri_listele()
        self.tarif_form_temizle()

        QMessageBox.information(
            self, "Başarılı",
            "Tarif kaydedildi."
        )

    # TARIFLERI LISTELEME

    def tarifleri_listele(self):

        self.tblTarifler.setRowCount(0)

        self.veritabani.cursor.execute("""
            SELECT id, ad, malzemeler
            FROM tarifler
            ORDER BY id
        """)

        tarifler = self.veritabani.cursor.fetchall()

        for tarif in tarifler:

            satir = self.tblTarifler.rowCount()

            self.tblTarifler.insertRow(satir)

            self.tblTarifler.setItem(satir, 0, QTableWidgetItem(str(tarif[0])))
            self.tblTarifler.setItem(satir, 1, QTableWidgetItem(tarif[1]))

        self.lblTarifSayi.setText(str(len(tarifler)))

    # TARIF SECME

    def tarif_sec(self, satir, sutun):

        self.secilen_tarif = (
            int(self.tblTarifler.item(satir, 0).text())
        )

        self.veritabani.cursor.execute("""
            SELECT ad, malzemeler, hazirlanis
            FROM tarifler
            WHERE id = ?
        """, (self.secilen_tarif,))

        tarif = self.veritabani.cursor.fetchone()

        if tarif is None:
            return

        self.txtTarifAdi.setText(tarif[0])

        self.txtHazirlanis.setPlainText(
            tarif[2] or ""
        )

        self.tblMalzemeler.setRowCount(0)

        for malzeme in json.loads(tarif[1]):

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

            QMessageBox.warning(
                self, "Uyarı",
                "Önce bir tarif seçiniz."
            )

            return

        ad = self.txtTarifAdi.text().strip()
        malzemeler = self.malzemeleri_al()

        if not ad or not malzemeler:

            QMessageBox.warning(
                self, "Uyarı",
                "Yemek adı ve malzeme boş olamaz."
            )

            return

        self.veritabani.cursor.execute("""
            UPDATE tarifler
            SET ad = ?,
                malzemeler = ?,
                hazirlanis = ?
            WHERE id = ?
        """, (
            ad,
            json.dumps(
                malzemeler, ensure_ascii=False
            ),
            self.txtHazirlanis.toPlainText(),
            self.secilen_tarif
        ))

        self.veritabani.baglanti.commit()

        self.tarifleri_listele()
        self.tarif_form_temizle()

        QMessageBox.information(
            self, "Başarılı",
            "Tarif güncellendi."
        )

    # TARIF SILME

    def tarif_sil(self):

        if self.secilen_tarif is None:

            QMessageBox.warning(
                self, "Uyarı",
                "Önce bir tarif seçiniz."
            )

            return

        cevap = QMessageBox.question(
            self, "Silme Onayı",
            "Tarifi silmek istediğinizden emin misiniz?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if cevap == QMessageBox.Yes:

            self.veritabani.cursor.execute("""
                DELETE FROM tarifler
                WHERE id = ?
            """, (self.secilen_tarif,))

            self.veritabani.baglanti.commit()

            self.tarifleri_listele()
            self.tarif_form_temizle()

    # FORM TEMIZLEME

    def tarif_form_temizle(self):

        self.txtTarifAdi.clear()
        self.txtMalzemeAdi.clear()
        self.txtHazirlanis.clear()
        self.tblMalzemeler.setRowCount(0)
        self.spnMalzemeMiktar.setValue(0)
        self.cmbMalzemeBirim.setCurrentIndex(0)
        self.tblTarifler.clearSelection()
        self.secilen_tarif = None

    # Veritabanini kapatma

    def closeEvent(self, event):

        self.veritabani.kapat()
        event.accept()


if __name__ == "__main__":
    app = QApplication([])
    pencere = AnaPencere()
    pencere.show()
    app.exec_()
