
import sys
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QLabel, QPushButton, QVBoxLayout # QWidget eklendi


class Pencere(QWidget):
    def __init__(self):
        super().__init__()

        dis = QVBoxLayout(self)          # DIŞ: dikey
        dis.addWidget(QLabel("Kaydedilsin mi?"))
 
        satir = QHBoxLayout()               # İÇ: yatay
        satir.addWidget(QPushButton("Evet"))
        satir.addWidget(QPushButton("Hayır"))
        dis.addLayout(satir)               # düzeni düzene ekle!

app = QApplication([])
pencere = Pencere()                     # sinifimizdan bir NESNE
pencere.show()
app.exec()
