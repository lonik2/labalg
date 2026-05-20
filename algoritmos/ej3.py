import numpy as np
import time
import matplotlib.pyplot as plt

def multiplicar_numpy(n):
    A = np.random.rand(n, n)
    B = np.random.rand(n, n)
    
    inicio = time.time()
    C = np.matmul(A, B)
    fin = time.time()
    
    return fin - inicio

tamanos_n = [10, 100, 500, 1000, 1500, 2000, 2500]
tiempos_numpy = []

for n in tamanos_n:
    duracion = multiplicar_numpy(n)
    tiempos_numpy.append(duracion)

plt.figure(figsize=(10, 6))

plt.plot(tamanos_n, tiempos_numpy, 'bo-', label='Tiempo Real')

plt.title('Multiplicación de Matrices: $O(n^3)$')
plt.xlabel('Dimensión de la matriz (n)')
plt.ylabel('Tiempo (segundos)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()