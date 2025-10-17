#3. Histograma de notes

#● Genera una llista amb notes d’alumnes (per exemple 30 valors entre 0 i 10).
#● Representa un histograma amb 5 intervals (0–2, 2–4, 4–6, 6–8, 8–10).


import matplotlib.pyplot as plt
import numpy as np

grades = np.random.uniform(0,10,30)
bins = [0, 2, 4, 6, 8, 10]

plt.hist(grades, bins=bins, color='skyblue', edgecolor='black')

plt.title("Histograma de notas de los alumnos")
plt.xlabel("Notas")
plt.ylabel("Número de alumnos")

plt.show()