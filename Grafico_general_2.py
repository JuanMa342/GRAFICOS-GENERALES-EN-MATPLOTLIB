import matplotlib.pyplot as plt
import numpy as np

# Datos de ejemplo
x = np.linspace(0,10,100)
y = np.sin(x)
y2 = np.cos(x)

# Vemos todos los estilos de gráficos disponibles en la librería MATPLOTLIB
print("Estilos disponibles: ",plt.style.available)

# Código del gráfico
plt.style.use('ggplot')
fig,ax = plt.subplots(figsize=(10,10))
ax.plot(x,y,label='Seno',color="green")
ax.plot(x,y2,label='Coseno',color="orange")
ax.set_facecolor('lightgrey')
ax.grid(True,linestyle='--',color='grey',alpha=0.7)
ax.set_title('Gráfico de Seno y Coseno con estilo GGPLOT modificado')
ax.set_xlabel('Eje X')
ax.set_ylabel('Eje Y')
ax.legend()
plt.show()