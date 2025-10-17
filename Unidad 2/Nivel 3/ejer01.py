#Distribució de dades

#● Donada una llista de 50 notes aleatòries entre 4 i 10.
#● Fes un gràfic amb sns.histplot i afegeix la corba de densitat (kde=True).


import matplotlib.pyplot as plt
import seaborn as sns
import random   

grades=[]

for i in range(50):

    grades.append(random.uniform(4,10));

sns.histplot(grades, bins=10, kde=True)

plt.title("Distribución de notas de los alumnos")
plt.xlabel("Notas")
plt.ylabel("Número de alumnos")

plt.show()

