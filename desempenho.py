import random
import csv

from algoritmos import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    shell_sort,
    merge_sort,
    quick_sort,
    heap_sort
)

# Lista dos algoritmos
algoritmos = [
    bubble_sort,
    selection_sort,
    insertion_sort,
    shell_sort,
    merge_sort,
    quick_sort,
    heap_sort
]

# Casos de teste
casos_teste = {
    "Aleatório": random.sample(range(1, 101), 50),
    "Ordenado": list(range(1, 51)),
    "Invertido": list(range(50, 0, -1)),
    "Repetidos": [5, 3, 8, 3, 1, 5, 7, 3, 2, 5]
}

def imprimir_tabela(resultados, caso):
    print("\n" + "=" * 70)
    print(f"COMPARAÇÃO DE DESEMPENHO - {caso}")
    print("=" * 70)

    print(f"{'Algoritmo':<18}{'Comparações':<15}{'Trocas':<12}{'Tempo (s)':<12}")
    print("-" * 70)

    for resultado in resultados:
        print(
            f"{resultado['algoritmo']:<18}"
            f"{resultado['comparacoes']:<15}"
            f"{resultado['trocas']:<12}"
            f"{resultado['tempo']:.6f}"
        )

def salvar_csv(resultados, caso):
    nome_arquivo = f"desempenho_{caso.lower()}.csv"
    
    with open(nome_arquivo, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([
            "Algoritmo",
            "Comparações",
            "Trocas",
            "Tempo (s)"
        ])

        for resultado in resultados:
            escritor.writerow([
                resultado["algoritmo"],
                resultado["comparacoes"],
                resultado["trocas"],
                resultado["tempo"]
            ])

    print(f"\nArquivo {nome_arquivo} salvo com sucesso!")

def executar_desempenho():
    for caso, vetor in casos_teste.items():
        resultados = []

        for algoritmo in algoritmos:
            resultado = algoritmo(vetor)
            resultados.append(resultado)

        imprimir_tabela(resultados, caso)

        # A linha abaixo ficará desativada.
        # A interface chamará esta função quando o usuário desejar exportar.
        # salvar_csv(resultados, caso)

    return resultados

if __name__ == "__main__":
    executar_desempenho()
