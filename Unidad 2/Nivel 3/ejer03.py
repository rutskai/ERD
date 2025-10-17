#Boxplot de rendiment

#● Llista de notes d’alumnes en 3 assignatures (Matemàtiques, Història i Anglès).
#● Fes un sns.boxplot per veure quina assignatura té més variabilitat.

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data = {
    'Matemáticas': [8, 7, 6, 9, 5, 6, 8, 7, 9, 6],
    'Historia': [7, 6, 8, 5, 7, 6, 7, 6, 8, 7],
    'Inglés': [6, 8, 5, 7, 6, 7, 6, 5, 8, 6]
}

df = pd.DataFrame(data)

plt.figure(figsize=(8,5))
#Tonos rositas
sns.boxplot(data=df, palette=['#FFC0CB', '#FFB6C1', '#FF69B4'])
plt.title('Distribución de notas por asignatura')
plt.ylabel('Nota')
plt.show()