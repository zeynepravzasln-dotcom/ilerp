import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton 
class SayacButonu(QPushButton):    # ORTAK olan yukarıda
    def __init__(self):
        super().__init__()
        self.sayac = 0
        self.setText("Tıkla (0)")
        self.clicked.connect(self.artir)
    def artir(self):
        self.sayac += 1
        self.setText(f"Tıkla ({self.sayac})")

app = QApplication([])
pencere = SayacButonu()              # sinifimizdan bir NESNE
pencere.show()
app.exec()