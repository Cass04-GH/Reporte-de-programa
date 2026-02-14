"""
benchmarks.py
Pruebas de rendimiento para Bubble Sort y QuickSort usando timeit.
- Mínimo 5 repeticiones por tamaño y por algoritmo.
- Dos escenarios: Aleatoria e Invertida.
- Guarda resultados en: Results/tabla_resultados.csv
"""

from __future__ import annotations

import csv
import random
import statistics
import timeit
from pathlib import Path

from sorting import bubble_sort, quicksort  # sorting.py está en la misma carpeta (Src)


# -----------------------------
# Configuración de pruebas
# -----------------------------
SIZES = [100, 1000, 5000, 10000]
REPETICIONES = 5
SEED = 42

random.seed(SEED)


# -----------------------------
# Generadores de listas
# -----------------------------
def generar_lista_aleatoria(n: int) -> list[int]:
    return [random.randint(0, n) for _ in range(n)]


def generar_lista_invertida(n: int) -> list[int]:
    return list(range(n, 0, -1))


# -----------------------------
# Medición con timeit
# -----------------------------
def medir_tiempo(func, data: list[int], repeticiones: int) -> tuple[float, float, list[float]]:
    tiempos = []
    for _ in range(repeticiones):
        # IMPORTANTE: medir sobre una copia para no afectar corridas siguientes
        copia = data.copy()
        t = timeit.timeit(lambda: func(copia), number=1)
        tiempos.append(t)

    promedio = statistics.mean(tiempos)
    desviacion = statistics.stdev(tiempos)  # requiere repeticiones >= 2 (aquí son 5)
    return promedio, desviacion, tiempos


def main():
    # Rutas (respeta tus nombres: Src / Results)
    root = Path(__file__).resolve().parents[1]          # carpeta raíz del proyecto
    results_dir = root / "Results"
    results_dir.mkdir(exist_ok=True)
    csv_path = results_dir / "tabla_resultados.csv"

    # Encabezados para CSV (tabla formal)
    rows = []
    header = ["tamaño_n", "escenario", "algoritmo", "repeticiones", "promedio_s", "desviacion_s"]

    print("Tamaño | Escenario  | Algoritmo | Reps | Promedio (s) | Desv (s)")
    print("-" * 70)

    for n in SIZES:
        escenarios = {
            "Aleatoria": generar_lista_aleatoria(n),
            "Invertida": generar_lista_invertida(n),
        }

        for escenario, lista in escenarios.items():
            # Validación rápida de corrección (una vez por caso)
            esperado = sorted(lista)
            if bubble_sort(lista) != esperado or quicksort(lista) != esperado:
                raise ValueError(f"Error: algún algoritmo no ordenó correctamente para n={n}, escenario={escenario}")

            # Bubble
            prom, desv, _ = medir_tiempo(bubble_sort, lista, REPETICIONES)
            print(f"{n:<5} | {escenario:<10} | Bubble    | {REPETICIONES:<4} | {prom:<12.6f} | {desv:.6f}")
            rows.append([n, escenario, "Bubble", REPETICIONES, prom, desv])

            # QuickSort
            prom, desv, _ = medir_tiempo(quicksort, lista, REPETICIONES)
            print(f"{n:<5} | {escenario:<10} | QuickSort | {REPETICIONES:<4} | {prom:<12.6f} | {desv:.6f}")
            rows.append([n, escenario, "QuickSort", REPETICIONES, prom, desv])

    # Guardar CSV
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

    print("\n✅ CSV guardado en:", csv_path)


if __name__ == "__main__":
    main()
