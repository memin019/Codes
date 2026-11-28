class BankaHesabi:
    def __init__(self,hesap_sahibi,bakiye=0):

        self.hesap_sahibi = hesap_sahibi
        self.bakiye = bakiye

    def para_yatir(self,miktar):

        self.bakiye += miktar
        print(f"Yeni bakiye: {self.bakiye}")

    def para_cek(self,miktar):
        if self.bakiye >= miktar:
            self.bakiye -= miktar
            print(f"Yeni bakiye: {self.bakiye}")
        else:
            print("Yetersiz bakiye!")

hesap = BankaHesabi("Emin")
hesap.para_yatir(100)
hesap.para_cek(50)
hesap.para_cek(60)