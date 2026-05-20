import time
import matplotlib.pyplot as plt
import numpy as np

def tiene_elementos_unicos(lista):
    n = len(lista)
    for i in range(n):
        for j in range(i + 1, n):
            
            if lista[i] == lista[j]:
                return False
                
    return True

def fuerza_bruta(lista):
    n = len(lista)
    for i in range(n):
        for j in range(i + 1, n):
            if lista[i] == lista[j]:
                return False
    return True

tamanos_n = [10, 100, 500, 1000, 2000, 3000]
tiempos_reales = []

for n in tamanos_n:
    lista_test = list(range(n))
    
    inicio = time.time()
    fuerza_bruta(lista_test)
    fin = time.time()
    
    tiempos_reales.append(fin - inicio)

plt.figure(figsize=(10, 6))

plt.plot(tamanos_n, tiempos_reales, 'ro-', label='Tiempo Medido')

plt.title('Fuerza Bruta')
plt.xlabel('Tamaño del input (n)')
plt.ylabel('Tiempo de ejecución (segundos)')
plt.legend()
plt.grid(True)
plt.show()