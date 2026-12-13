import matplotlib.pyplot as plt

gunler = ['Pazartesi', 'Sali', 'Carsamba', 'Persembe', 'Cuma', 'Cumartesi', 'Pazar']
sicakliklar = [22, 24, 19, 23, 25, 27, 21]

plt.plot(gunler, sicakliklar, color='red', marker='o')
plt.xlabel('Günler')
plt.ylabel('Sicakliklar')
plt.title('Haftalik Sicaklik Degisimleri')
plt.show()