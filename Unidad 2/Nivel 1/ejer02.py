#Gràfic de barres de fruita preferida:

#● Dona una llista amb fruites i una llista amb el nombre de persones que les han triat.
#● Representa-ho amb un gràfic de barres.
#● Pinta cada barra d’un color diferent.

import matplotlib.pyplot as plt

fig, ax = plt.subplots()

fruits = ['Manzana', 'Arándano', 'Cereza', 'Naranja']
people = [40, 100, 30, 55]



bar_colors = ['hotpink', 'plum', 'orchid', 'peachpuff']

ax.bar(fruits, people, color=bar_colors)

plt.xlabel("Fruta")
plt.ylabel("Número de personas")
plt.title("Fruta preferida de los participantes")

plt.show()