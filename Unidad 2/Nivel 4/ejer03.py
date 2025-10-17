#Anàlisi d’un dataset senzill (CSV)

#● Cerca un fitxer CSV petit (p. ex. notes d’alumnes o vendes mensuals).
#● Carrega’l amb pandas i fes:

#● Gràfic de barres amb vendes mensuals.
#● Gràfic de línia amb l’evolució.
#● Histograma de la distribució.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Ruth\Documents\Trabajo\ERD - Datos\ejercicios\Nivell 4\monthly_sales.csv")
print(df)

#● Gràfic de barres.
plt.figure(figsize=(8,5))
plt.bar(df['Month'], df['Sales'], color='#FFB6C1')
plt.xlabel('Meses')
plt.ylabel('Ventas')
plt.title('Ventas mensuales')
plt.show()

#● Gràfic de línia amb l’evolució.
plt.plot(df['Month'], df['Sales'], marker='o', linestyle='-', color='#FF69B4')
plt.xlabel('Meses')
plt.ylabel('Ventas')
plt.title('Evolución de ventas')
plt.grid(True)
plt.show()

# Histograma de la distribución de ventas
plt.figure(figsize=(8,5))
plt.hist(df['Sales'], bins=6, color='#FFB6C1', edgecolor='black')
plt.xlabel('Ventas')
plt.ylabel('Frecuencia')
plt.title('Distribución de ventas')
plt.show()