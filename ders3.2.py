import sys
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

class SayacButonu(QPushButton):   # geçen hafta
    def __init__(self):
        super().__init__()
        self.sayac = 0
        self.clicked.connect(self.artir)
        self.setText("Tıkla (0)")
    def artir(self):
        self.sayac += 1
        self.setText(f"Tıkla ({self.sayac})")

class RenkliSayac(SayacButonu):
    def __init__(self, renk):
        super().__init__()               # 1) önce ata kursun
        self.renk = renk

    # 2) Tıklama anında çalışması için artir metodunu eziyoruz (override)
    def artir(self):
        super().artir()                  # Önce ata sınıfın sayacı artırmasını sağla
        if self.sayac >= 5:             # Sayaç 5 veya fazla olunca renk değiştir
            self.setStyleSheet(f"background-color: {self.renk};")

class DuranSayac(SayacButonu):
    def __init__(self):
        super().__init__()
    
    def artir(self):
        super().artir()
        if self.sayac >= 10:
            self.setEnabled(False)        # 10 veya fazla olunca butonu pasif yap

           

app = QApplication([])
pencere = QWidget()
pencere.setWindowTitle("hafta 3")
duzen = QVBoxLayout(pencere) 

buton = RenkliSayac("red")    
buton2 = DuranSayac()

duzen.addWidget(buton)     
duzen.addWidget(buton2)


pencere.show()
app.exec()