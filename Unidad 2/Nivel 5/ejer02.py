#Comparació visual

#● Fes dos gràfics diferents (per exemple barres i circular) sobre les mateixes dades.
#● Comenta quin mostra millor la informació i per què.
#● Dashboards senzills
#● Crea una finestra amb 4 gràfics diferents (subplot).
#● Exemple: vendes, histograma, scatter i circular.

import matplotlib.pyplot as plt

months = ["Ene", "Feb", "Mar", "Abr", "May"]
sales = [50, 60, 75, 70, 85]  # Ventas mensuales coherentes

plt.figure(figsize=(12,5))

# Gráfico de barras 
plt.subplot(1, 2, 1)  # 1 fila, 2 columnas, primer gráfico
plt.bar(months, sales, color='#ff69b4')
plt.title("Ventas mensuales - Barras")
plt.xlabel("Mesess")
plt.ylabel("Número de ventas")

# Gráfico circular 
plt.subplot(1, 2, 2)  
plt.pie(sales, labels=months, autopct='%1.1f%%', 
        colors=['#ffb6c1','#ff69b4','#ffc0cb','#ff1493','#ff69b4'])
plt.title("Ventas mensuales - Circular")

plt.tight_layout() 
plt.show()