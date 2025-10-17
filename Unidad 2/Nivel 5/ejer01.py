#Personalització completa

#● Tria qualsevol gràfic i:
#○ Canvia colors, gruix de línia, tipus de punts.
#○ Afegeix títol, subtítol i llegenda.
#○ Desa’l en un fitxer PNG amb plt.savefig("graf.png").

import matplotlib.pyplot as plt

#Gráfico del Nivel 1, ejer 1
months = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
temperatures = [5, 7, 10, 15, 20, 25, 28, 27, 22, 16, 10, 6]


import matplotlib.pyplot as plt
plt.figure(figsize=(10,6))
plt.plot(months, temperatures, color='#FF1493', marker='o', linestyle='--', linewidth=3, markersize=8, label='Temp. media')


plt.title("Temperaturas medias anuales", fontsize=16, fontweight='bold')
plt.suptitle("Datos de ejemplo de un año", fontsize=10, y=0.94)
plt.xlabel("Meses")
plt.ylabel("Temperatura")
plt.legend()
plt.grid(True, linestyle=':', color='pink', alpha=0.5)


plt.savefig("graf.png", dpi=300, bbox_inches='tight')
plt.show()