import numpy as np
import pandas as pd

adimlar = np.array([8000,12000,6500,10000,15000,4000,9000])
gunler = ["Pazartesi","Sali","Carsamba","Persembe","Cuma","Cumartesi","Pazar"]

toplam = np.sum(adimlar)
ort = np.mean(adimlar)

print(f"Haftalik toplam adim sayisi: {toplam}\n")
print(f"Gunluk ortalama adim sayisi: {ort:.0f}\n")

df = pd.DataFrame({
    "Gun": gunler,
    "Adim Sayisi": adimlar
})

onbin = df[df["Adim Sayisi"] > 10000]

print("10000 adimdan fazla adim atilan gunler:\n")
print(onbin)