#1. Comparació de vendes

#● Vendes de dos productes (A i B) durant 6 mesos.
#● Fes un gràfic de línia amb dues sèries i llegenda.


import matplotlib.pyplot as plt

months = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]

salesA = [150, 40, 18, 220, 210, 230]
salesB = [12, 180, 160, 200, 190, 21]

fig, ax = plt.subplots()

ax.plot(months, salesA, color="pink", label="Product A")
ax.plot(months, salesB, color="blue", label="Product B")

ax.set_xlabel("Meses")
ax.set_ylabel("Ventas")

ax.legend()
ax.set_title("Ventas por mes")

plt.show()