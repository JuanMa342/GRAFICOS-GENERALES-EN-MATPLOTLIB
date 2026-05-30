import matplotlib.pyplot as plt
import numpy as np

# Vemos todos los estilos de gráficos disponibles en la librería MATPLOTLIB
print("Estilos disponibles: ",plt.style.available)
print('''
Para profundizar en todos los gráficos y código disponibles para hacer usando la biblioteca o librería "MATPLOTLIB",
debemos ir a "matplotlib.org".
''')

# Código del gráfico
fig,ax = plt.subplots()
fruits = ['apple','blueberry','cherry','orange']
counts = [40,100,30,55]
bar_labels = ['red','blue','_red','orange']
bar_colors = ['tab:red','tab:blue','tab:red','tab:orange']
ax.bar(fruits,counts,label=bar_labels,color=bar_colors)
ax.set_ylabel('Fruit supply')
ax.set_title('Fruit supply by kind and color')
ax.legend(title='Fruit color')
plt.show()