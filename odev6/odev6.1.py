import numpy as np
import pandas as pd

veri = {
    'Musteri': ['Ahmet', 'Ayse', 'Mehmet', 'Fatma', 'Ali'],
    'Yas': [25, np.nan, 30, 22, np.nan],
    'Harcanma': [1200, 850, np.nan, 3000, 1500]
}

df = pd.DataFrame(veri)
print(df)

isna = df.isna().sum()
print("\nEksik veriler:\n")
print(isna)

ort = df['Yas'].mean()
df['Yas'] = df['Yas'].fillna(ort)

med = df['Harcanma'].median()
df['Harcanma'] = df['Harcanma'].fillna(med)

print("\nSon durum:\n")
print(df)