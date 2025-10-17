#Enquesta de xarxes socials

#● Simula dades d’ús de xarxes socials (WhatsApp, Instagram, TikTok, Twitter,Facebook).
#● Representa-ho en un gràfic circular.
#● Compara-ho amb un gràfic de barres.

import matplotlib.pyplot as plt

socialMedia = ['WhatsApp', 'Instagram', 'TikTok', 'Twitter', 'Facebook']
time = [90, 75, 60, 30, 45]

pinkShades = ['#FFC0CB', '#FFB6C1', '#FF69B4', '#FF1493', '#DB7093']

# Gráfico circular
plt.figure(figsize=(6,6))
plt.pie(time, labels=socialMedia, autopct='%1.1f%%', startangle=140, colors=pinkShades)
plt.title('Uso diario de redes sociales')
plt.show()

# Comparación de gráfico de barras
plt.figure(figsize=(8,5))
plt.bar(socialMedia, time, color=pinkShades)
plt.xlabel("Redes sociales")
plt.ylabel("Tiempo de uso (minutos)")
plt.title("Comparación de uso diario de redes sociales")
plt.show()