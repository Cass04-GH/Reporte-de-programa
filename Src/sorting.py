"""
sorting.py
Implementaciones de Bubble Sort y QuickSort.

Nota: ambas funciones regresan una NUEVA lista ordenada (no modifican la original).
"""

from __future__ import annotations
from typing import List


def bubble_sort(lista: List[int]) -> List[int]:
    """
    Ordena una lista usando Bubble Sort.

    Complejidad esperada:
    - Peor caso: O(n^2)
    - Mejor caso (con early-exit si ya está ordenada): O(n)
    """
    arr = lista.copy()
    n = len(arr)

    for i in range(n):
        swapped = False
        # Después de cada pasada, el mayor queda al final (por eso n - 1 - i)
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # Si no hubo intercambios, ya está ordenada
        if not swapped:
            break

    return arr


def quicksort(lista: List[int]) -> List[int]:
    """
    Ordena una lista usando QuickSort (versión recursiva).

    Justificación (para tu reporte):
    - Se elige recursiva por claridad y por ser la forma más directa de expresar
      "divide y vencerás". Para tamaños moderados (hasta 10,000) funciona bien.
    - Nota: Python tiene límite de recursión; en casos muy grandes o muy malos
      pivotes, una versión iterativa sería más robusta.

    Complejidad esperada:
    - Promedio: O(n log n)
    - Peor caso: O(n^2) (si el pivote divide muy mal repetidamente)
    """
    arr = lista.copy()

    def _qs(a: List[int]) -> List[int]:
        if len(a) <= 1:
            return a

        # Pivote: elemento del medio (mejor que usar el primero para listas casi ordenadas)
        pivot = a[len(a) // 2]

        left = [x for x in a if x < pivot]
        middle = [x for x in a if x == pivot]
        right = [x for x in a if x > pivot]

        return _qs(left) + middle + _qs(right)

    return _qs(arr)


if __name__ == "__main__":
    # Prueba rápida manual
    data = [5, 1, 4, 2, 8]
    print("Original:", data)
    print("Bubble  :", bubble_sort(data))
    print("Quick   :", quicksort(data))
    print("Sigue igual original?:", data)
