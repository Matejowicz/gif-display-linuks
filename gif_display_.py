
import sys
from pathlib import Path

from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QMovie, QPainter
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QListWidget, QFileDialog, QVBoxLayout,
    QHBoxLayout, QMessageBox
)


class GIFLabel(QLabel):
    """Wyświetla GIF bez zmieniania rozmiaru samej animacji."""

    def __init__(self, movie):
        super().__init__()
        self.movie = movie
        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        pixmap = self.movie.currentPixmap()

        if not pixmap.isNull():
            scaled = pixmap.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            x = (self.width() - scaled.width()) // 2
            y = (self.height() - scaled.height()) // 2

            painter.drawPixmap(x, y, scaled)


class OknoGIF(QWidget):

    def __init__(self, sciezka):
        super().__init__()

        self.sciezka = sciezka

        self.setWindowTitle(Path(sciezka).name)
        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.movie = QMovie(sciezka)
        self.movie.setCacheMode(
            QMovie.CacheMode.CacheAll
        )

        if not self.movie.isValid():
            raise ValueError("Nie można odczytać tego pliku GIF.")

        self.movie.jumpToFrame(0)

        rozmiar = self.movie.currentPixmap().size()

        if rozmiar.isEmpty():
            rozmiar = QSize(400, 300)

        self.label = GIFLabel(self.movie)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.label)

        self.resize(rozmiar)

        self.movie.frameChanged.connect(
            lambda _: self.label.update()
        )

        self.movie.start()


class MenedzerGIF(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Menedżer GIF")
        self.resize(430, 480)

        self.pliki = []
        self.otwarte_okna = []

        self.lista = QListWidget()

        self.dodaj_btn = QPushButton("Dodaj GIF")
        self.uruchom_btn = QPushButton("URUCHOM GIF")
        self.usun_btn = QPushButton("Usuń z listy")

        self.dodaj_btn.clicked.connect(self.dodaj_gif)
        self.uruchom_btn.clicked.connect(self.uruchom_gif)
        self.usun_btn.clicked.connect(self.usun_gif)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Lista plików GIF:"))
        layout.addWidget(self.lista)
        layout.addWidget(self.dodaj_btn)
        layout.addWidget(self.uruchom_btn)
        layout.addWidget(self.usun_btn)

    def dodaj_gif(self):
        pliki, _ = QFileDialog.getOpenFileNames(
            self,
            "Wybierz pliki GIF",
            str(Path.home()),
            "Pliki GIF (*.gif)"
        )

        for plik in pliki:
            if plik not in self.pliki:
                self.pliki.append(plik)
                self.lista.addItem(Path(plik).name)

    def usun_gif(self):
        indeks = self.lista.currentRow()

        if indeks >= 0:
            self.lista.takeItem(indeks)
            self.pliki.pop(indeks)

    def uruchom_gif(self):
        indeks = self.lista.currentRow()

        if indeks < 0:
            QMessageBox.information(
                self,
                "Brak wyboru",
                "Najpierw wybierz GIF z listy."
            )
            return

        sciezka = self.pliki[indeks]

        try:
            okno = OknoGIF(sciezka)

            # Każde kliknięcie tworzy NOWE, niezależne okno.
            self.otwarte_okna.append(okno)

            okno.destroyed.connect(
                lambda _, o=okno: self.usun_z_pamieci(o)
            )

            okno.show()

        except Exception as blad:
            QMessageBox.critical(
                self,
                "Błąd GIF",
                str(blad)
            )

    def usun_z_pamieci(self, okno):
        if okno in self.otwarte_okna:
            self.otwarte_okna.remove(okno)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    menedzer = MenedzerGIF()
    menedzer.show()

    sys.exit(app.exec())
