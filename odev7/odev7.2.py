import pandas as pd
df = pd.DataFrame({
    'Egitim_Seviyesi': ['Ilkokul', 'Lise', 'Universite', 'Lise', 'Ilkokul'],
    'Sehir': ['Istanbul', 'Ankara', 'Izmir', 'Ankara', 'Istanbul'],
})
print(df)

egitim_sirasi = {
    'Ilkokul': 0,
    'Lise': 1,
    'Universite': 2
}
df['Egitim_Seviyesi'] = df['Egitim_Seviyesi'].map(egitim_sirasi)

df = pd.get_dummies(df, columns=['Sehir'], dtype=int)
print("\nSon Liste:\n")
print(df)
