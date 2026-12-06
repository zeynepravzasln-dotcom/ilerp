import sys
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

class SayacButonu(QPushButton):    # ORTAK olan yukarıda
    def __init__(self):
        super().__init__()
        self.sayac = 0
        self.setText("Tıkla (0)")
        self.clicked.connect(self.artir)
    
    def artir(self):
        self.sayac += 1
        self.setText(f"Tıkla ({self.sayac})")


class RenkliSayac(SayacButonu):
    def __init__(self, renk):
        super().__init__()           # 1) önce ata kursun
        self.setStyleSheet(f"background:{renk}")  # 2) sonra farkın

app = QApplication([])
 
kirmizi = RenkliSayac("#ef4444")
mavi    = RenkliSayac("#3b82f6")     # tek sınıf, her renk


pencere = QWidget()
pencere.setWindowTitle("hafta 2")
duzen = QHBoxLayout(pencere)
duzen.addWidget(kirmizi)
duzen.addWidget(mavi)

pencere.show()
app.exec()