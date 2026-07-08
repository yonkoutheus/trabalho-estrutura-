from algoritmos import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    shell_sort,
    merge_sort,
    quick_sort,
    heap_sort
)


def executar_testes():

    algoritmos = [
        bubble_sort,
        selection_sort,
        insertion_sort,
        shell_sort,
        merge_sort,
        quick_sort,
        heap_sort
    ]


    testes = {

        "Aleatório": [8, 5, 2, 9, 1, 7],

        "Ordenado": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],

        "Invertido": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],

        "Repetidos": [5, 3, 5, 1, 3, 8, 2, 2, 9, 4]

    }


    for nome_teste, vetor in testes.items():

        print("\n" + "=" * 60)
        print("Teste:", nome_teste)
        print("Quantidade de elementos:", len(vetor))
        print("=" * 60)


        for algoritmo in algoritmos:

            resultado = algoritmo(vetor.copy())


            correto = resultado["vetor"] == sorted(vetor)


            print(
                f"{resultado['algoritmo']:<18}"
                f" | Comparações: {resultado['comparacoes']:<5}"
                f" | Trocas: {resultado['trocas']:<5}"
                f" | Tempo: {resultado['tempo']:.8f}s"
                f" | {'OK' if correto else 'ERRO'}"
            )


if __name__ == "__main__":
    executar_testes()