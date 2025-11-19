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
        posiciones.append(posicion_actual)  # Guarda la nueva posición
        
    return posiciones

def visualizar_multiples_caminos(num_simulaciones, num_pasos):
    """
    Visualiza múltiples caminos aleatorios en la misma gráfica.
    Args:
        num_simulaciones: Número de caminos aleatorios a simular
        num_pasos: Número de pasos en cada simulación
    """
    plt.figure(figsize=(12, 7))
    
    # Ejecutar múltiples simulaciones
    for i in range(num_simulaciones):
        trayectoria = simulacion_camino_aleatorio_1d(num_pasos)
        # Usar transparencia baja para ver la densidad de caminos
        plt.plot(trayectoria, alpha=0.05, color='blue', linewidth=0.5)
    
    plt.title(f'Simulación de {num_simulaciones} Caminos Aleatorios Unidimensionales')
    plt.xlabel('Número de Pasos')
    plt.ylabel('Posición')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='red', linestyle='--', linewidth=1, label='Origen')
    plt.legend()
    plt.show()

def estadisticas_caminos(num_simulaciones, num_pasos):
    """
    Calcula y visualiza estadísticas de múltiples caminos aleatorios.
    """
    posiciones_finales = []
    
    # Recopilar posiciones finales de todas las simulaciones
    for _ in range(num_simulaciones):
        trayectoria = simulacion_camino_aleatorio_1d(num_pasos)
        posiciones_finales.append(trayectoria[-1])
    
    # Crear figura con dos subgráficas
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Histograma de posiciones finales
    ax1.hist(posiciones_finales, bins=50, edgecolor='black', alpha=0.7)
    ax1.set_title(f'Distribución de Posiciones Finales\n({num_simulaciones} simulaciones)')
    ax1.set_xlabel('Posición Final')
    ax1.set_ylabel('Frecuencia')
    ax1.axvline(x=0, color='red', linestyle='--', linewidth=2, label='Origen')
    ax1.grid(True, alpha=0.3)
    ax1.legend()
    
    # Estadísticas
    promedio = sum(posiciones_finales) / len(posiciones_finales)
    ax2.text(0.1, 0.9, 'Estadísticas:', transform=ax2.transAxes, 
             fontsize=14, fontweight='bold')
    ax2.text(0.1, 0.75, f'Número de simulaciones: {num_simulaciones}', 
             transform=ax2.transAxes, fontsize=11)
    ax2.text(0.1, 0.65, f'Número de pasos: {num_pasos}', 
             transform=ax2.transAxes, fontsize=11)
    ax2.text(0.1, 0.55, f'Posición final promedio: {promedio:.2f}', 
             transform=ax2.transAxes, fontsize=11)
    ax2.text(0.1, 0.45, f'Posición final máxima: {max(posiciones_finales)}', 
             transform=ax2.transAxes, fontsize=11)
    ax2.text(0.1, 0.35, f'Posición final mínima: {min(posiciones_finales)}', 
             transform=ax2.transAxes, fontsize=11)
    ax2.axis('off')
    
    plt.tight_layout()
    plt.show()

# --- Uso del programa ---
if __name__ == "__main__":
    NUM_SIMULACIONES = 500  # Número de caminos aleatorios a simular
    NUM_PASOS = 5  # Número de pasos en cada camino
    
    print(f"Ejecutando {NUM_SIMULACIONES} simulaciones con {NUM_PASOS} pasos cada una...")
    
    # Opción 1: Visualizar todos los caminos superpuestos
    visualizar_multiples_caminos(NUM_SIMULACIONES, NUM_PASOS)
    
    # Opción 2: Visualizar estadísticas de las simulaciones
    estadisticas_caminos(NUM_SIMULACIONES, NUM_PASOS)