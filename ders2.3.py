import sys
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

class SayacButonu(QPushButton):   # ORTAK ata
    def __init__(self):
        super().__init__()
        self.sayac = 0
        self.setText("Tıkla (0)")     # metni baştan kur!
        self.clicked.connect(self.artir)
   
    def artir(self):
        self.sayac += 1
        self.setText(f"Tıkla ({self.sayac})")

class RenkliSayac(SayacButonu):
    def __init__(self, renk):
        super().__init__()           # 1) önce ata kursun
        self.setStyleSheet(f"background:{renk}")  # 2) sonra farkın

if __name__ == "__main__":
    app = QApplication([])
 
    kirmizi = RenkliSayac("#ef4444")
    mavi    = RenkliSayac("#3b82f6")   
    yesil   = RenkliSayac("#22c55e")  # tek sınıf, her renk

    pencere = QWidget()
    pencere.setWindowTitle("Renkli tıklama paneli")
    duzen = QVBoxLayout(pencere)
    duzen.addWidget(kirmizi)
    duzen.addWidget(mavi)
    duzen.addWidget(yesil)
    pencere.show()
    app.exec()
