import sys
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

class SayacButonu(QPushButton):
    ad = "Normal"

    def __init__(self, metin=""):
        super().__init__()
        self.sayac = 0
        self.guncelle()
        self.clicked.connect(self.artir)

    def artir(self):
        self.sayac += 1
        self.guncelle()

    def guncelle(self):
        self.setText(f"{self.ad}: {self.sayac}")
        

class RenkliButon(SayacButonu):   # H3: 5'te kırmızı
    ad = "Renkli"
    def artir(self):
        super().artir()
        if self.sayac >= 5:
            self.setStyleSheet("background:#ef4444")
 
class CiftButon(SayacButonu):     # H3: ikişer sayar
    ad = "Çift"
    def artir(self):
        self.sayac += 2
        self.guncelle()
 
class LimitliButon(SayacButonu):  # H3: 10'da durur
    ad = "Limitli"
    def artir(self):
        if self.sayac < 10:
            super().artir()

if __name__ == "__main__":
    app = QApplication(sys.argv)   # butonlar için gerekli

    butonlar = [SayacButonu(), RenkliButon(),
                CiftButon(), LimitliButon()]
    for _ in range(12):            # "Hepsini artır" 12 kez
        for b in butonlar:
            b.artir()              # aynı çağrı...

    for b in butonlar:
        print(b.text())            # ...dört farklı sonuç            