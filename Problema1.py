import random

def MAXMIN(arr, i=0, ValorMaximo=-1, ValorMinimo=10000):
    
    if i == len(arr):
        return ValorMaximo, ValorMinimo

    if arr[i] % 3 == 0:
        if arr[i] > ValorMaximo:
            ValorMaximo = arr[i]
        if arr[i] < ValorMinimo:
            ValorMinimo = arr[i]

    return MAXMIN(arr, i + 1, ValorMaximo, ValorMinimo)

n = int(input("Ingrese el tamaño del arreglo: "))

arreglo = [random.randint(10, 9999) for _ in range(n)]
print("Arreglo:", arreglo)

maximo, minimo = MAXMIN(arreglo)

if maximo != -1 and minimo != 10000:
    promedio = (maximo + minimo) / 2
    print(f"Máximo múltiplo de 3: {maximo}\nMínimo múltiplo de 3: {minimo}\nEl promedio es: {promedio}")    
else:
    print("No hay múltiplos de 3 en el arreglo.")