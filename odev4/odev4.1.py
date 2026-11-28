class araba:
    def __init__(self,marka,model,yil):
        self.marka = marka
        self.model = model
        self.yil = yil

    def bilgi_ver(self):
        print(f"Marka: {self.marka} , Model: {self.model} , Yil: {self.yil}")

araba1 = araba("Ford","Mustang",2024)
araba2 = araba("Honda","Civic",2025)

araba1.bilgi_ver()
araba2.bilgi_ver()