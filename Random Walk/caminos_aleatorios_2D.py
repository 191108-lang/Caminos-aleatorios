import numpy as np
import matplotlib.pyplot as plt

def camino_aleatorio_2d(n_pasos, n_caminos=1):
    """
    Genera caminos aleatorios en 2D
    
    Parámetros:
    n_pasos: número de pasos por camino
    n_caminos: número de caminos a generar
    """
    caminos = []
    
    for _ in range(n_caminos):
        # Posición inicial en (0, 0)
        x = [0]
        y = [0]
        
        for _ in range(n_pasos):
            # Movimiento aleatorio: arriba, abajo, izquierda, derecha
            direccion = np.random.choice(['arriba', 'abajo', 'izquierda', 'derecha'])
            
            if direccion == 'arriba':
                x.append(x[-1])
                y.append(y[-1] + 1)
            elif direccion == 'abajo':
                x.append(x[-1])
                y.append(y[-1] - 1)
            elif direccion == 'izquierda':
                x.append(x[-1] - 1)
                y.append(y[-1])
            else:  # derecha
                x.append(x[-1] + 1)
                y.append(y[-1])
        
        caminos.append((x, y))
    
    return caminos

def graficar_caminos(caminos):
    """
    Grafica los caminos aleatorios generados
    """
    plt.figure(figsize=(12, 10))
    
    colores = plt.cm.rainbow(np.linspace(0, 1, len(caminos)))
    
    for i, (x, y) in enumerate(caminos):
        plt.plot(x, y, color=colores[i], alpha=0.6, linewidth=1.5, label=f'Camino {i+1}')
        plt.plot(x[0], y[0], 'go', markersize=10, label='Inicio' if i == 0 else '')
        plt.plot(x[-1], y[-1], 'ro', markersize=10, label='Final' if i == 0 else '')
    
    plt.grid(True, alpha=0.3)
    plt.xlabel('Posición X', fontsize=12)
    plt.ylabel('Posición Y', fontsize=12)
    plt.title('Caminos Aleatorios en 2D', fontsize=14, fontweight='bold')
    plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
    plt.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
    
    if len(caminos) <= 10:
        plt.legend(loc='best', fontsize=9)
    
    plt.tight_layout()
    plt.show()

# Parámetros configurables
numero_pasos = 1000     # Pasos por camino
numero_caminos = 500      # Número de caminos diferentes

# Generar y graficar
print(f"Generando {numero_caminos} caminos aleatorios con {numero_pasos} pasos cada uno...")
caminos = camino_aleatorio_2d(numero_pasos, numero_caminos)
graficar_caminos(caminos)

# Estadísticas
print("\n=== Estadísticas de los caminos ===")
for i, (x, y) in enumerate(caminos):
    distancia_final = np.sqrt(x[-1]**2 + y[-1]**2)
    print(f"Camino {i+1}: Posición final ({x[-1]}, {y[-1]}), Distancia del origen: {distancia_final:.2f}")