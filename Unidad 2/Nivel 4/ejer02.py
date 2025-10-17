#Evolució d’un equip esportiu

#● Punts guanyats per un equip en cada jornada de lliga.
#● Fes un gràfic de línia i marca la jornada amb millor resultat amb un punt vermell.

import matplotlib.pyplot as plt


matchdays = list(range(1, 11))
points = [2, 3, 1, 3, 0, 3, 2, 3, 1, 3]


max_points = max(points)
best_matchdays = []

for matchday, points_this_day in enumerate(points, 1):
    if points_this_day == max(points):
        best_matchdays.append(matchday)

# Line chart
plt.figure(figsize=(8,5))
plt.plot(matchdays, points, marker='o', linestyle='-', color='#FF69B4', label='Goles por cada Jornada de liga')  # pink line


for i in best_matchdays:
    plt.plot(i, points[i-1], 'ro', markersize=10, label='Mejor jornada' if i == best_matchdays[0] else "")

plt.xlabel('Jornada')
plt.ylabel('Goles')
plt.title('Evolución de los goles del equipo')
plt.xticks(matchdays)
plt.legend()
plt.grid(True)
plt.show()