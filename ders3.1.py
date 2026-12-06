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
        if self.sayac >= 5:
            self.setStyleSheet(f"background-color: {renk};")

app = QApplication([])
pencere = SayacButonu()
pencere.setWindowTitle("hafta 3")
duzen = QHBoxLayout(pencere)     
buton = RenkliSayac("red")         
duzen.addWidget(buton)
pencere.show()
app.exec()