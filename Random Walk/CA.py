import matplotlib.pyplot as plt
import random

def simulacion_camino_aleatorio_1d(num_pasos):
    """
    Simula un camino aleatorio unidimensional.

    Args:
        num_pasos: El número total de pasos en la simulación.

    Returns:
        Una lista que contiene la posición en cada paso.
    """
    posiciones = [0]  # Comienza en la posición 0 (origen)
    posicion_actual = 0

    for _ in range(num_pasos):
        # Decide la dirección del paso: +1 (derecha) o -1 (izquierda)
        px = random.choice([1, 2, 3, 4, 5])
        if px == 1:
            paso = 1
        else:
            paso = -1
        posicion_actual += paso
        posiciones.append(posicion_actual) # Guarda la nueva posición
        
    return posiciones

def visualizar_camino_aleatorio(posiciones):
    """
    Visualiza el camino aleatorio usando matplotlib.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(posiciones, marker='o', linestyle='-', markersize=2, label='Posición a lo largo del tiempo')
    plt.title('Simulación de Camino Aleatorio Unidimensional')
    plt.xlabel('Número de Pasos')
    plt.ylabel('Posición')
    plt.grid(True)
    plt.legend()
    plt.show()

# --- Uso del programa ---
if __name__ == "__main__":
    NUM_PASOS = 5  # Define el número de pasos para la simulación
    trayectoria = simulacion_camino_aleatorio_1d(NUM_PASOS)
    visualizar_camino_aleatorio(trayectoria)