import matplotlib.pyplot as plt
import numpy as np

# Datos de ejemplo
x = np.linspace(0,10,100)
y = np.sin(x)

# Código del gráfico
fig = plt.figure(figsize=(10,6))
ax = fig.add_subplot(1,1,1)
ax.set_xlim(0,10)
ax.set_ylim(-1.5,1.5)
line, = ax.plot(x,y,label='Seno')
text = ax.text(2,np.sin(2),'Punto',fontsize=12,color="blue")
ax.legend()
plt.show()