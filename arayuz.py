
from pathlib import Path
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow


class AnaPencere(QMainWindow):

    def __init__(self):
        super().__init__()

        yol = Path(__file__).resolve().parent / "mutfak.ui"

        uic.loadUi(str(yol), self)

        self.stackedWidget.setCurrentIndex(0)

        # Menü butonlarının bağlantıları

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


if __name__ == "__main__":
    app = QApplication([])
    pencere = AnaPencere()
    pencere.show()
    app.exec_()
