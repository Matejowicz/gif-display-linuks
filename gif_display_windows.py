
import sys
import json
from pathlib import Path

from PyQt6.QtCore import Qt, QSize, pyqtSignal
from PyQt6.QtGui import QMovie, QPainter
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QListWidget,
    QFileDialog,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
)


CONFIG_FILE = Path(__file__).with_name("gif_config_windows.json")


class GIFLabel(QWidget):
    """Rysuje klatki GIF-a z zachowaniem proporcji."""

    def __init__(self, movie):
        super().__init__()

        self.movie = movie
        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )
        self.setMinimumSize(80, 80)

        self.movie.frameChanged.connect(self.update)

    def paintEvent(self, event):
        pixmap = self.movie.currentPixmap()

        if pixmap.isNull():
            return

        painter = QPainter(self)
        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        scaled = pixmap.scaled(
            self.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        x = (self.width() - scaled.width()) // 2
        y = (self.height() - scaled.height()) // 2

        painter.drawPixmap(x, y, scaled)


class PasekPrzesuwania(QWidget):

    def __init__(self, nazwa):
        super().__init__()

        self._pozycja_przeciagniecia = None
        self.setFixedHeight(38)
        self.setCursor(Qt.CursorShape.SizeAllCursor)
        self.setStyleSheet(
            "background-color: rgb(28, 33, 43);"
            "border-bottom: 2px solid rgb(0, 184, 217);"
        )

        etykieta = QLabel(f"PRZESUŃ OKNO   |   {nazwa}")
        etykieta.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents
        )
        etykieta.setStyleSheet(
            "color: white;"
            "background: transparent;"
            "font-weight: bold;"
        )

        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 0, 12, 2)
        layout.addWidget(etykieta)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._pozycja_przeciagniecia = (
                event.globalPosition().toPoint()
                - self.window().frameGeometry().topLeft()
            )
            event.accept()
            return

        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if (
            self._pozycja_przeciagniecia is not None
            and event.buttons() & Qt.MouseButton.LeftButton
        ):
            self.window().move(
                event.globalPosition().toPoint()
                - self._pozycja_przeciagniecia
            )
            event.accept()
            return

        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._pozycja_przeciagniecia = None
            event.accept()
            return

        super().mouseReleaseEvent(event)


class OknoGIF(QWidget):

    zamkniete = pyqtSignal(object)

    def __init__(self, sciezka):
        super().__init__()

        self.sciezka = sciezka

        self.setWindowTitle(
            f"GIF Display - {Path(sciezka).name}"
        )

        self.setWindowFlags(
            self.windowFlags()
            | Qt.WindowType.FramelessWindowHint
        )
        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.movie = QMovie(sciezka)
        self.movie.setCacheMode(
            QMovie.CacheMode.CacheAll
        )

        if not self.movie.isValid():
            raise ValueError("Nie można odczytać pliku GIF.")

        self.movie.jumpToFrame(0)

        rozmiar = self.movie.currentPixmap().size()

        if rozmiar.isEmpty():
            rozmiar = QSize(400, 300)

        self.label = GIFLabel(self.movie)
        self.pasek = PasekPrzesuwania(Path(sciezka).name)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.pasek)
        layout.addWidget(self.label)

        self.resize(
            QSize(
                rozmiar.width(),
                rozmiar.height() + self.pasek.height()
            )
        )

        self.movie.start()

    def closeEvent(self, event):
        self.movie.stop()
        self.zamkniete.emit(self)
        super().closeEvent(event)


class MenedzerGIF(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("GIF Display Windows")
        self.resize(440, 500)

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

        layout.addWidget(
            QLabel("Wybierz plik GIF:")
        )
        layout.addWidget(self.lista)
        layout.addWidget(self.dodaj_btn)
        layout.addWidget(self.uruchom_btn)
        layout.addWidget(self.usun_btn)

        self.wczytaj_liste()

    def wczytaj_liste(self):
        if not CONFIG_FILE.exists():
            return

        try:
            dane = json.loads(
                CONFIG_FILE.read_text(encoding="utf-8")
            )

            for plik in dane.get("gifs", []):
                if Path(plik).is_file():
                    self.dodaj_do_listy(plik)

        except (OSError, ValueError):
            pass

    def zapisz_liste(self):
        dane = {"gifs": self.pliki}

        CONFIG_FILE.write_text(
            json.dumps(dane, indent=4, ensure_ascii=False),
            encoding="utf-8"
        )

    def dodaj_do_listy(self, plik):
        if plik not in self.pliki:
            self.pliki.append(plik)
            self.lista.addItem(Path(plik).name)

    def dodaj_gif(self):
        pliki, _ = QFileDialog.getOpenFileNames(
            self,
            "Wybierz pliki GIF",
            str(Path.home()),
            "Pliki GIF (*.gif)"
        )

        for plik in pliki:
            self.dodaj_do_listy(plik)

        self.zapisz_liste()

    def usun_gif(self):
        indeks = self.lista.currentRow()

        if indeks < 0:
            return

        self.lista.takeItem(indeks)
        self.pliki.pop(indeks)
        self.zapisz_liste()

    def uruchom_gif(self):
        indeks = self.lista.currentRow()

        if indeks < 0:
            QMessageBox.information(
                self,
                "Informacja",
                "Najpierw wybierz GIF z listy."
            )
            return

        sciezka = self.pliki[indeks]

        try:
            # Za każdym kliknięciem powstaje nowe okno.
            okno = OknoGIF(sciezka)

            self.otwarte_okna.append(okno)

            okno.zamkniete.connect(
                self.usun_z_pamieci
            )

            okno.show()

        except Exception as blad:
            QMessageBox.critical(
                self,
                "Błąd",
                str(blad)
            )

    def usun_z_pamieci(self, okno):
        if okno in self.otwarte_okna:
            self.otwarte_okna.remove(okno)

    def closeEvent(self, event):
        for okno in self.otwarte_okna[:]:
            okno.close()

        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    menedzer = MenedzerGIF()
    menedzer.show()

    sys.exit(app.exec())
