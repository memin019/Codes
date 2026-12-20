import pandas as pd
df = pd.DataFrame({
    'Calisan': ['Ali', 'Veli', 'Ayşe', 'Fatma', 'Ahmet', 'Mehmet', 'Can'],
    'Maas': [25000, 27000, 24000, 26000, 28000, 250000, 23000],
})

print(df)

ort = df['Maas'].mean()
medyan = df['Maas'].median()
print(f"\nOrtalama maas: {ort:.0f}\n")
print(f"Medyan maas: {medyan:.0f}\n")

df_temiz = df[df['Maas'] < 100000]

print("Temizlenmis veri:\n")
print(df_temiz)

ort_temiz = df_temiz['Maas'].mean()
medyan_temiz = df_temiz['Maas'].median()
print(f"\nTemizlenmis ortalama maas: {ort_temiz:.0f}\n")
print(f"Temizlenmis medyan maas: {medyan_temiz:.0f}\n")

print(f"Ortalamalar arasindaki fark: {ort - ort_temiz:.0f}")
print(f"Medyanlar arasindaki fark: {medyan - medyan_temiz:.0f}")