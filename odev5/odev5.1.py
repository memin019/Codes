import numpy as np

notlar =  np.array([50,75,90,60,85])

ort = np.mean(notlar)
yuksek = np.max(notlar)
dusuk = np.min(notlar)

print(f"Sinif ortalamasi: {ort}, En yuksek not: {yuksek}, En dusuk not: {dusuk}")