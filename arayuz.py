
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

    # Veritabanini kapatma

    def closeEvent(self, event):

        self.veritabani.kapat()
        event.accept()


if __name__ == "__main__":
    app = QApplication([])
    pencere = AnaPencere()
    pencere.show()
    app.exec_()
