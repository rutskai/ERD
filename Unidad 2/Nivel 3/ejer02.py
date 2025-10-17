#Gràfic de dispersió (scatter plot)

#● Genera dues llistes: hores d’estudi i notes obtingudes.
#● Representa-les amb un scatter plot.
#● Interpreta si hi ha relació entre les variables.

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

studyHours = np.random.uniform(1, 10, 10)
grades = np.random.uniform(1, 10, 10)

sns.scatterplot(x=studyHours, y=grades, s=100, color='skyblue')
plt.xlabel("Horas de estudio")
plt.ylabel("Nota obtenida")
plt.title("Relación entre horas de estudio y notas")
plt.show()