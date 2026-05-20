import time
import matplotlib.pyplot as plt
import numpy as np

def busqueda_lineal(lista, objetivo):
    ops = 0
    for i in range(len(lista)):
        ops += 1 # Comparación del if
        if lista[i] == objetivo:
            return i, ops
    return -1, ops

def busqueda_binaria(lista, objetivo):
    ops = 0
    bajo = 0
    alto = len(lista) - 1
    ops += 2 # Asignaciones iniciales
    
    while bajo <= alto:
        ops += 1 # Comparación del while
        medio = (bajo + alto) // 2
        ops += 1 # Cálculo del medio
        
        if lista[medio] == objetivo:
            ops += 1 # Comparación del if
            return medio, ops
        elif lista[medio] < objetivo:
            ops += 2 # Comparación del elif + asignación
            bajo = medio + 1
        else:
            ops += 2 # Comparación del elif (fallida) + asignación
            alto = medio - 1
    return -1, ops

def testear_rendimiento():
    tamanos = [10, 50, 100, 150, 200, 250, 300]
    tiempos_lineal = []
    tiempos_binaria = []

    for n in tamanos:
        # Crear lista ordenada (requisito para binaria)
        lista = list(range(n))
        objetivo = n - 1 # Peor escenario: el elemento está al final
        
        # Test Lineal
        inicio = time.time()
        busqueda_lineal(lista, objetivo)
        tiempos_lineal.append(time.time() - inicio)
        
        # Test Binaria
        inicio = time.time()
        busqueda_binaria(lista, objetivo)
        tiempos_binaria.append(time.time() - inicio)

    # Graficar
    plt.figure(figsize=(10, 6))
    plt.plot(tamanos, tiempos_lineal, label='Búsqueda Lineal O(n)', marker='o')
    plt.plot(tamanos, tiempos_binaria, label='Búsqueda Binaria O(log n)', marker='s')
    
    plt.title('Busquedas lineal y binaria')
    plt.xlabel('Tamaño de la lista (n)')
    plt.ylabel('Tiempo (segundos)')
    plt.legend()
    plt.grid(True)
    plt.show()

# Ejecutar el test
testear_rendimiento()