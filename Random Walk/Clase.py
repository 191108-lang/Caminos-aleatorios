import numpy as np
import matplotlib.pyplot as plt

# 1. Definir los parámetros de la distribución
media = 0
desviacion_estandar = 1
cantidad_muestras = 1000

# 2. Generar datos con la distribución normal
datos = np.random.normal(loc=media, scale=desviacion_estandar, size=cantidad_muestras)

# 3. Crear el histograma y la curva de densidad
plt.figure(figsize=(8, 6)) # Tamaño de la figura
plt.hist(datos, bins=30, density=True, alpha=0.6, color='g') # Crea el histograma

# 4. Calcular y graficar la función de densidad de probabilidad (PDF)
xmin, xmax = plt.xlim()
x = np.linspace(xmin, xmax, 100)
p = (1 / (desviacion_estandar * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - media) / desviacion_estandar)**2)
plt.plot(x, p, 'k', linewidth=2)

# 5. Añadir títulos y etiquetas
title = "Distribución Normal (μ={}, σ={})".format(media, desviacion_estandar)
plt.title(title)
plt.xlabel("Valor")
plt.ylabel("Densidad")

# 6. Mostrar la gráfica
plt.show()