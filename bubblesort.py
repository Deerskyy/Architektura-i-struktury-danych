def bubble_sort(lista):
    iterations = 0
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            iterations += 1
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista, iterations
