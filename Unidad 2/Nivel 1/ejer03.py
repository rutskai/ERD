#3. Gràfic circular (pie chart):
#● Percentatges d’ús de navegadors: Chrome 65%, Firefox 20%, Safari 10%, Altres 5%.
#● Representa-ho amb un gràfic circular i mostra el percentatge a cada porció.

import matplotlib.pyplot as plt
import numpy as np

browsers = ["Chrome", "Firefox", "Safari", "Otros"]
percentages = [65, 20, 10, 5]

fig, ax = plt.subplots()

colors = ["pink", "hotpink", "violet", "thistle"]
ax.pie(percentages, labels=browsers, colors=colors, autopct='%1.1f%%')
ax.set_title("Número de usuarios de los navegadores")

plt.show()