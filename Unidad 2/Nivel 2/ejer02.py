#Gràfic de barres apilades

#En una classe hi ha alumnes que fan esport:
#● Futbol: nois = 12, noies = 6
#● Bàsquet: nois = 10, noies = 8
#● Volei: nois = 5, noies = 12
#● Representa-ho en un gràfic de barres apilades (nois i noies).

import matplotlib.pyplot as plt
import numpy as np

sports = ["Fútbol", "Basquet", "Volei"]

sex_counts = {
    'chicos': np.array([12, 10, 5]),
    'chicas': np.array([6, 8, 12]),
}
width = 0.6 

colors = {'chicos': 'blue', 'chicas': 'pink'}

fig, ax = plt.subplots()

bottom = np.zeros(len(sports))

for sex, counts in sex_counts.items():
    p = ax.bar(sports, counts, width, label=sex, bottom=bottom, color=colors[sex])
    bottom += counts

ax.set_title("Número de chicos y chicas en cada deporte ")
ax.legend()

plt.show()