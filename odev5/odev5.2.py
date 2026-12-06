import pandas as pd

liste = {
    "meyveler": ["elma","armut","cilek","muz"],
    "fiyat": [20,25,50,45],
    "stok": [50,60,70,50]
    }

df = pd.DataFrame(liste)
print(df)

kirktan_fazla = df[df["fiyat"] > 40]
print("\nFiyati 40TL'den fazla olan meyveler:\n")
print(kirktan_fazla)