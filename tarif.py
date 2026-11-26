
import json

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout,
    QLineEdit, QTextEdit, QComboBox,
    QDoubleSpinBox, QTableWidget,
    QTableWidgetItem, QMessageBox,
    QHeaderView, QAbstractItemView
)


class TarifYonetimi(QWidget):

    def __init__(self, veritabani):

        super().__init__()

        self.veritabani = veritabani
        self.secilen_tarif = None

        # Veritabani tablosu

        self.veritabani.cursor.execute("""
            CREATE TABLE IF NOT EXISTS tarifler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT NOT NULL,
                malzemeler TEXT NOT NULL,
                hazirlanis TEXT
            )
        """)

        self.veritabani.baglanti.commit()

        # Sayfa tasarimi

        layout = QVBoxLayout()

        baslik = QLabel("Tarif Yönetimi")
        baslik.setStyleSheet(
            "font-size: 28px; color: #29483c;"
        )

        layout.addWidget(baslik)

        self.yemek_adi = QLineEdit()
        self.yemek_adi.setPlaceholderText(
            "Yemek adını giriniz"
        )

        layout.addWidget(QLabel("Yemek Adı:"))
        layout.addWidget(self.yemek_adi)

        # Malzeme bilgileri

        self.malzeme_adi = QLineEdit()
        self.malzeme_adi.setPlaceholderText(
            "Malzeme adı"
        )

        self.miktar = QDoubleSpinBox()
        self.miktar.setRange(0.01, 100000)
        self.miktar.setValue(1)

        self.birim = QComboBox()
        self.birim.addItems([
            "Adet", "Kg", "Gram", "Litre", "Ml"
        ])

        malzeme_ekle = QPushButton("Malzeme Ekle")

        malzeme_layout = QHBoxLayout()

        malzeme_layout.addWidget(self.malzeme_adi)
        malzeme_layout.addWidget(self.miktar)
        malzeme_layout.addWidget(self.birim)
        malzeme_layout.addWidget(malzeme_ekle)

        layout.addWidget(QLabel("Gerekli Malzemeler:"))
        layout.addLayout(malzeme_layout)

        # Malzeme tablosu

        self.malzeme_tablosu = QTableWidget()
        self.malzeme_tablosu.setColumnCount(3)

        self.malzeme_tablosu.setHorizontalHeaderLabels([
            "Malzeme", "Miktar", "Birim"
        ])

        self.malzeme_tablosu.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.malzeme_tablosu.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self.malzeme_tablosu.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.malzeme_tablosu.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        layout.addWidget(self.malzeme_tablosu)

        malzeme_sil = QPushButton("Seçili Malzemeyi Sil")
        layout.addWidget(malzeme_sil)

        # Hazirlanis bilgisi

        self.hazirlanis = QTextEdit()

        self.hazirlanis.setPlaceholderText(
            "Yemeğin nasıl hazırlandığını yazınız..."
        )

        self.hazirlanis.setMaximumHeight(100)

        layout.addWidget(QLabel("Hazırlanışı:"))
        layout.addWidget(self.hazirlanis)

        # Tarif kaydetme butonu

        kaydet = QPushButton("+ Tarif Kaydet")

        layout.addWidget(kaydet)

        # Kayitli tarifler

        layout.addWidget(QLabel("Kayıtlı Tarifler:"))

        self.tarif_tablosu = QTableWidget()
        self.tarif_tablosu.setColumnCount(2)

        self.tarif_tablosu.setHorizontalHeaderLabels([
            "Yemek Adı", "Malzeme Sayısı"
        ])

        self.tarif_tablosu.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tarif_tablosu.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self.tarif_tablosu.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.tarif_tablosu.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        layout.addWidget(self.tarif_tablosu)

        guncelle = QPushButton("Tarif Güncelle")
        sil = QPushButton("Tarif Sil")
        temizle = QPushButton("Yeni Tarif")

        islem_layout = QHBoxLayout()

        islem_layout.addWidget(guncelle)
        islem_layout.addWidget(sil)
        islem_layout.addWidget(temizle)

        layout.addLayout(islem_layout)

        # Buton tasarimlari

        stil = """
            QPushButton {
                background-color: #426653;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 6px;
                font-size: 14px;
            }

            QPushButton:hover {
                background-color: #638b72;
            }
        """

        for buton in [
            malzeme_ekle, kaydet,
            guncelle, temizle
        ]:
            buton.setStyleSheet(stil)

        for buton in [sil, malzeme_sil]:

            buton.setStyleSheet("""
                QPushButton {
                    background-color: #b94a48;
                    color: white;
                    padding: 10px;
                    border-radius: 6px;
                }
            """)

        self.setLayout(layout)

        # Buton baglantilari

        malzeme_ekle.clicked.connect(
            self.malzeme_ekle
        )

        malzeme_sil.clicked.connect(
            self.malzeme_sil
        )

        kaydet.clicked.connect(
            self.tarif_kaydet
        )

        guncelle.clicked.connect(
            self.tarif_guncelle
        )

        sil.clicked.connect(
            self.tarif_sil
        )

        temizle.clicked.connect(
            self.form_temizle
        )

        self.tarif_tablosu.cellClicked.connect(
            self.tarif_sec
        )

        self.tarifleri_listele()

    # MALZEME EKLEME

    def malzeme_ekle(self):

        ad = self.malzeme_adi.text().strip()

        if not ad:

            QMessageBox.warning(
                self, "Uyarı",
                "Malzeme adını giriniz."
            )

            return

        satir = self.malzeme_tablosu.rowCount()

        self.malzeme_tablosu.insertRow(satir)

        bilgiler = [
            ad,
            str(self.miktar.value()),
            self.birim.currentText()
        ]

        for sutun, bilgi in enumerate(bilgiler):

            self.malzeme_tablosu.setItem(
                satir, sutun,
                QTableWidgetItem(bilgi)
            )

        self.malzeme_adi.clear()
        self.miktar.setValue(1)

    # MALZEME SILME

    def malzeme_sil(self):

        secilenler = (
            self.malzeme_tablosu.selectionModel()
            .selectedRows()
        )

        if secilenler:

            self.malzeme_tablosu.removeRow(
                secilenler[0].row()
            )

    # MALZEMELERI LISTEYE ALMA

    def malzemeleri_al(self):

        malzemeler = []

        for satir in range(
            self.malzeme_tablosu.rowCount()
        ):

            malzeme = {
                "ad": self.malzeme_tablosu.item(
                    satir, 0
                ).text(),

                "miktar": float(
                    self.malzeme_tablosu.item(
                        satir, 1
                    ).text()
                ),

                "birim": self.malzeme_tablosu.item(
                    satir, 2
                ).text()
            }

            malzemeler.append(malzeme)

        return malzemeler

    # TARIF KAYDETME

    def tarif_kaydet(self):

        ad = self.yemek_adi.text().strip()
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
            self.hazirlanis.toPlainText()
        ))

        self.veritabani.baglanti.commit()

        self.tarifleri_listele()
        self.form_temizle()

        QMessageBox.information(
            self, "Başarılı",
            "Tarif kaydedildi."
        )

    # TARIFLERI LISTELEME

    def tarifleri_listele(self):

        self.tarif_tablosu.setRowCount(0)

        self.veritabani.cursor.execute("""
            SELECT id, ad, malzemeler
            FROM tarifler
            ORDER BY id
        """)

        tarifler = self.veritabani.cursor.fetchall()

        for tarif in tarifler:

            satir = self.tarif_tablosu.rowCount()

            self.tarif_tablosu.insertRow(satir)

            ad = QTableWidgetItem(tarif[1])

            ad.setData(Qt.UserRole, tarif[0])

            self.tarif_tablosu.setItem(
                satir, 0, ad
            )

            sayi = len(json.loads(tarif[2]))

            self.tarif_tablosu.setItem(
                satir, 1,
                QTableWidgetItem(str(sayi))
            )

    # TARIF SECME

    def tarif_sec(self, satir, sutun):

        self.secilen_tarif = (
            self.tarif_tablosu.item(satir, 0)
            .data(Qt.UserRole)
        )

        self.veritabani.cursor.execute("""
            SELECT ad, malzemeler, hazirlanis
            FROM tarifler
            WHERE id = ?
        """, (self.secilen_tarif,))

        tarif = self.veritabani.cursor.fetchone()

        if tarif is None:
            return

        self.yemek_adi.setText(tarif[0])

        self.hazirlanis.setPlainText(
            tarif[2] or ""
        )

        self.malzeme_tablosu.setRowCount(0)

        for malzeme in json.loads(tarif[1]):

            satir = self.malzeme_tablosu.rowCount()

            self.malzeme_tablosu.insertRow(satir)

            bilgiler = [
                malzeme["ad"],
                str(malzeme["miktar"]),
                malzeme["birim"]
            ]

            for sutun, bilgi in enumerate(bilgiler):

                self.malzeme_tablosu.setItem(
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

        ad = self.yemek_adi.text().strip()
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
            self.hazirlanis.toPlainText(),
            self.secilen_tarif
        ))

        self.veritabani.baglanti.commit()

        self.tarifleri_listele()
        self.form_temizle()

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
            self.form_temizle()

    # FORM TEMIZLEME

    def form_temizle(self):

        self.yemek_adi.clear()
        self.malzeme_adi.clear()
        self.hazirlanis.clear()
        self.malzeme_tablosu.setRowCount(0)
        self.miktar.setValue(1)
        self.birim.setCurrentIndex(0)
        self.tarif_tablosu.clearSelection()
        self.secilen_tarif = None
s