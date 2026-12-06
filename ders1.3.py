from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout
 
class Pencere(QWidget):                 # QWidget'tan KALITIM
    def __init__(self):                 # kurucu metot
        super().__init__()              # ust sinifin kurucusu
        self.setWindowTitle("Hafta 1")  # self = bu nesnenin kendisi
        btn = QPushButton("Tıkla")
        btn.clicked.connect(self.tiklandi)   # sinyal -> slot
 
        duzen = QVBoxLayout(self)
        duzen.addWidget(btn)
 
    def tiklandi(self):                 # bir METOT (davranis)
        print("Nesne yonelimli!")
 
app = QApplication([])
pencere = Pencere()                     # sinifimizdan bir NESNE
pencere.show()
app.exec()