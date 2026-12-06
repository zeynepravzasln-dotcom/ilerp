
import sys
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

class SayacButonu(QPushButton):
    def __init__(self , a=""):
        super().__init__(a)

class KirmiziButon(SayacButonu):   # sadece FARK
    def __init__(self , a=""):
        super().__init__(a)
        self.setStyleSheet("background:#ef4444")
 
class MaviButon(SayacButonu):
    def __init__(self , a=""):
        super().__init__(a)
        self.setStyleSheet("background:#3b82f6")

app = QApplication([])
pencere = QWidget()
duzen = QHBoxLayout(pencere)

btn1 = KirmiziButon("Kırmızı")
btn2 = MaviButon("Mavi")

duzen.addWidget(btn1)
duzen.addWidget(btn2)

pencere.show()
app.exec()