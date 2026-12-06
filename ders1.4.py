import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton

class SayacPenceresi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sayaç")
        self.sayac = 0                  # OZNITELIK (durum)
 
        self.etiket = QLabel("Değer: 0")
        btn = QPushButton("artir (+1)")
        btn.clicked.connect(self.artir) # olay -> metot
 
        duzen = QVBoxLayout(self)
        duzen.addWidget(self.etiket)
        duzen.addWidget(btn)
    def artir(self):
        self.sayac += 1
        self.etiket.setText(f"Değer: {self.sayac}")

app = QApplication([])
pencere = SayacPenceresi()              # sinifimizdan bir NESNE
pencere.show()
app.exec()