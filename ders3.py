
class Hayvan:
    def __init__(self, ad):
        self.ad = ad
 
class Kedi(Hayvan):
    def __init__(self, ad, renk):
        super().__init__(ad)     # ad'ı ataya GEÇİR (o kursun)
        self.renk = renk         # kalanı kendin
 
k = Kedi("Tekir", "sarı")        # k.ad="Tekir", k.renk="sarı"

print  (k.ad)   # Tekir
print  (k.renk) # sarı