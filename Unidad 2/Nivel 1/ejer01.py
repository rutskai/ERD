#1. Gràfic de línia de temperatures:

#● Llista amb les temperatures mitjanes de cada mes d’un any.
#● Fes un gràfic de línia amb punts.
#● Afegeix títol i etiquetes als eixos.

import matplotlib.pyplot as plt
import numpy as np

fig, ax=plt.subplots()

temperatures = [5, 7, 10, 15, 20, 25, 28, 27, 22, 16, 10, 6]

months =["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


ax.plot( months, temperatures, marker="o", linewidth=2)
ax.set_ylim(0, 30);
ax.set_xlabel("Meses")
ax.set_ylabel("Temperatura")
ax.set_title("Temperaturas medias anuales")

plt.show()