import sys
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout
from PySide6.QtGui import QPainter, QColor, QPolygonF
from PySide6.QtCore import Qt, QRectF, QPointF


# ---------- Sol slayt: ata sınıf ----------
class Cizim(QWidget):
    renk = "#221c8c"

    def paintEvent(self, olay):          # Qt KENDİSİ çağırır
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(self.renk))
        self.ciz(p, self.width(), self.height())
        p.end()                          # EKLENDİ: boyamayı bitir

    def ciz(self, p, w, h):              # çocuklar ezecek
        pass


# ---------- Sağ slayt: çocuk sınıflar ----------
class KareCizim(Cizim):
    renk = "#7dd3fc"

    def ciz(self, p, w, h):
        p.drawRect(QRectF(.2*w, .2*h, .6*w, .6*h))


class DaireCizim(Cizim):
    renk = "#f472b6"

    def ciz(self, p, w, h):
        p.drawEllipse(QRectF(.2*w, .2*h, .6*w, .6*h))


class UcgenCizim(Cizim):
    renk = "#fbbf24"

    def ciz(self, p, w, h):
        p.drawPolygon(QPolygonF([QPointF(w/2, .15*h),
                                 QPointF(.85*w, .85*h),
                                 QPointF(.15*w, .85*h)]))


# ---------- EKLENDİ: uygulamayı başlatan kısım ----------



if __name__ == "__main__":
    app = QApplication(sys.argv)

    pencere = QWidget()
    pencere.setWindowTitle("Qt Çağırır, Nesne Kendini Çizer")
    duzen = QHBoxLayout(pencere)

    for c in [KareCizim(), DaireCizim(), UcgenCizim()]:
        c.setMinimumSize(150, 150)
        duzen.addWidget(c)

    pencere.resize(520, 200)
    pencere.show()
    sys.exit(app.exec())