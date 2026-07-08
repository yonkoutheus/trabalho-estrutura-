import time

def criar_resultado(nome_algoritmo, vetor, comparacoes, trocas, tempo):
    """
    Cria o padrão de retorno utilizado por todos os algoritmos.
    """
    return {
        "algoritmo": nome_algoritmo,
        "vetor": vetor,
        "comparacoes": comparacoes,
        "trocas": trocas,
        "tempo": tempo
    }

# ==========================================================
# 1 - BUBBLE SORT
# ==========================================================

def bubble_sort(vetor):
    """
    Ordena um vetor utilizando o algoritmo Bubble Sort.
    """

    inicio = time.perf_counter()

    vetor_ordenado = vetor.copy()

    comparacoes = 0
    trocas = 0

    tamanho = len(vetor_ordenado)

    for passagem in range(tamanho - 1):

        houve_troca = False

        for posicao in range(tamanho - 1 - passagem):

            comparacoes += 1

            if vetor_ordenado[posicao] > vetor_ordenado[posicao + 1]:

                temporario = vetor_ordenado[posicao]

                vetor_ordenado[posicao] = vetor_ordenado[posicao + 1]

                vetor_ordenado[posicao + 1] = temporario

                trocas += 1

                houve_troca = True


        if not houve_troca:
            break


    fim = time.perf_counter()

    return criar_resultado(
        "Bubble Sort",
        vetor_ordenado,
        comparacoes,
        trocas,
        fim - inicio
    )

# ==========================================================
# 2 - SELECTION SORT
# ==========================================================

def selection_sort(vetor):
    """
    Ordena um vetor utilizando o algoritmo Selection Sort.
    """
    inicio = time.perf_counter()

    vetor_ordenado = vetor.copy()

    comparacoes = 0
    trocas = 0

    tamanho = len(vetor_ordenado)

    for posicao_atual in range(tamanho - 1):

        menor_elemento = posicao_atual

        for proxima_posicao in range(posicao_atual + 1, tamanho):

            comparacoes += 1

            if vetor_ordenado[proxima_posicao] < vetor_ordenado[menor_elemento]:

                menor_elemento = proxima_posicao

        if menor_elemento != posicao_atual:

            temporario = vetor_ordenado[posicao_atual]

            vetor_ordenado[posicao_atual] = vetor_ordenado[menor_elemento]

            vetor_ordenado[menor_elemento] = temporario

            trocas += 1

    fim = time.perf_counter()

    return criar_resultado(
        "Selection Sort",
        vetor_ordenado,
        comparacoes,
        trocas,
        fim - inicio
    )

# ==========================================================
# 3 - INSERTION SORT
# ==========================================================

def insertion_sort(vetor):
    """
    Ordena um vetor utilizando o algoritmo Insertion Sort.
    """

    inicio = time.perf_counter()

    vetor_ordenado = vetor.copy()

    comparacoes = 0
    trocas = 0

    tamanho = len(vetor_ordenado)

    for posicao_atual in range(1, tamanho):

        elemento_atual = vetor_ordenado[posicao_atual]

        posicao_anterior = posicao_atual - 1

        while posicao_anterior >= 0:

            comparacoes += 1

            if vetor_ordenado[posicao_anterior] > elemento_atual:

                vetor_ordenado[posicao_anterior + 1] = (
                    vetor_ordenado[posicao_anterior]
                )

                trocas += 1

                posicao_anterior -= 1

            else:

                break
                
        vetor_ordenado[posicao_anterior + 1] = elemento_atual

    fim = time.perf_counter()

    return criar_resultado(
        "Insertion Sort",
        vetor_ordenado,
        comparacoes,
        trocas,
        fim - inicio
    )

# ==========================================================
# 4 - SHELL SORT
# ==========================================================

def shell_sort(vetor):
    """
    Ordena um vetor utilizando o algoritmo Shell Sort.

    O Shell Sort é uma melhoria do Insertion Sort,
    realizando comparações entre elementos distantes
    antes de ordenar elementos próximos.
    """

    inicio = time.perf_counter()

    vetor_ordenado = vetor.copy()

    comparacoes = 0
    trocas = 0

    tamanho = len(vetor_ordenado)

    intervalo = tamanho // 2


    while intervalo > 0:

        for posicao in range(intervalo, tamanho):

            elemento_atual = vetor_ordenado[posicao]

            posicao_anterior = posicao


            while posicao_anterior >= intervalo:

                comparacoes += 1


                if vetor_ordenado[posicao_anterior - intervalo] > elemento_atual:

                    vetor_ordenado[posicao_anterior] = (
                        vetor_ordenado[posicao_anterior - intervalo]
                    )

                    trocas += 1

                    posicao_anterior -= intervalo


                else:

                    break



            vetor_ordenado[posicao_anterior] = elemento_atual


        intervalo //= 2



    fim = time.perf_counter()


    return criar_resultado(
        "Shell Sort",
        vetor_ordenado,
        comparacoes,
        trocas,
        fim - inicio
    )



# ==========================================================
# 5 - MERGE SORT
# ==========================================================

def merge_sort(vetor):
    """
    Ordena um vetor utilizando o algoritmo Merge Sort.

    Utiliza a estratégia de divisão e conquista:
    divide o vetor em partes menores e depois junta
    as partes ordenadas.
    """

    inicio = time.perf_counter()

    comparacoes = [0]
    trocas = [0]

    vetor_ordenado = dividir_merge(
        vetor.copy(),
        comparacoes,
        trocas
    )
    fim = time.perf_counter()

    return criar_resultado(
        "Merge Sort",
        vetor_ordenado,
        comparacoes[0],
        trocas[0],
        fim - inicio
    )
    
def dividir_merge(vetor, comparacoes, trocas):
    """
    Divide o vetor até chegar em listas unitárias.
    """
    if len(vetor) <= 1:

        return vetor
    meio = len(vetor) // 2

    esquerda = dividir_merge(
        vetor[:meio],
        comparacoes,
        trocas
    )
    direita = dividir_merge(
        vetor[meio:],
        comparacoes,
        trocas
    )

    return juntar_merge(
        esquerda,
        direita,
        comparacoes,
        trocas
    )

def juntar_merge(esquerda, direita, comparacoes, trocas):
    """
    Junta duas listas ordenadas em uma única lista.
    """
    resultado = []

    indice_esquerda = 0
    indice_direita = 0

    while indice_esquerda < len(esquerda) and indice_direita < len(direita):

        comparacoes[0] += 1

        if esquerda[indice_esquerda] <= direita[indice_direita]:

            resultado.append(esquerda[indice_esquerda])

            indice_esquerda += 1
        else:

            resultado.append(direita[indice_direita])

            indice_direita += 1

            trocas[0] += 1

    while indice_esquerda < len(esquerda):

        resultado.append(esquerda[indice_esquerda])

        indice_esquerda += 1

    while indice_direita < len(direita):

        resultado.append(direita[indice_direita])

        indice_direita += 1

    return resultado
# ==========================================================
# 6 - QUICK SORT
# ==========================================================

def quick_sort(vetor):
    """
    Ordena um vetor utilizando o algoritmo Quick Sort.

    Utiliza a estratégia de divisão e conquista,
    escolhendo um pivô e separando elementos menores
    e maiores que ele.
    """

    inicio = time.perf_counter()

    comparacoes = [0]
    trocas = [0]


    vetor_ordenado = vetor.copy()


    ordenar_quick(
        vetor_ordenado,
        0,
        len(vetor_ordenado) - 1,
        comparacoes,
        trocas
    )


    fim = time.perf_counter()


    return criar_resultado(
        "Quick Sort",
        vetor_ordenado,
        comparacoes[0],
        trocas[0],
        fim - inicio
    )



def ordenar_quick(vetor, inicio, fim, comparacoes, trocas):

    """
    Função auxiliar responsável pela divisão recursiva.
    """
    if inicio < fim:

        posicao_pivo = particionar(
            vetor,
            inicio,
            fim,
            comparacoes,
            trocas
        )

        ordenar_quick(
            vetor,
            inicio,
            posicao_pivo - 1,
            comparacoes,
            trocas
        )

        ordenar_quick(
            vetor,
            posicao_pivo + 1,
            fim,
            comparacoes,
            trocas
        )

def particionar(vetor, inicio, fim, comparacoes, trocas):

    """
    Escolhe o último elemento como pivô
    e organiza os elementos ao redor dele.
    """

    pivo = vetor[fim]

    indice_menor = inicio - 1

    for posicao_atual in range(inicio, fim):

        comparacoes[0] += 1

        if vetor[posicao_atual] <= pivo:

            indice_menor += 1

            vetor[indice_menor], vetor[posicao_atual] = (
                vetor[posicao_atual],
                vetor[indice_menor]
            )

            trocas[0] += 1

    vetor[indice_menor + 1], vetor[fim] = (
        vetor[fim],
        vetor[indice_menor + 1]
    )

    trocas[0] += 1

    return indice_menor + 1

# ==========================================================
# 7 - HEAP SORT
# ==========================================================

def heap_sort(vetor):
    """
    Ordena um vetor utilizando o algoritmo Heap Sort.

    Utiliza uma estrutura chamada Heap Máximo,
    onde o maior elemento é colocado no início
    do vetor e retirado progressivamente.
    """

    inicio = time.perf_counter()

    vetor_ordenado = vetor.copy()

    comparacoes = [0]
    trocas = [0]

    tamanho = len(vetor_ordenado)

    # Construção do Heap Máximo

    for indice in range(tamanho // 2 - 1, -1, -1):

        construir_heap(
            vetor_ordenado,
            tamanho,
            indice,
            comparacoes,
            trocas
        )

    # Extração dos elementos

    for fim in range(tamanho - 1, 0, -1):

        vetor_ordenado[0], vetor_ordenado[fim] = (
            vetor_ordenado[fim],
            vetor_ordenado[0]
        )

        trocas[0] += 1

        construir_heap(
            vetor_ordenado,
            fim,
            0,
            comparacoes,
            trocas
        )

    fim = time.perf_counter()

    return criar_resultado(
        "Heap Sort",
        vetor_ordenado,
        comparacoes[0],
        trocas[0],
        fim - inicio
    )

def construir_heap(vetor, tamanho, raiz, comparacoes, trocas):

    """
    Mantém a propriedade do Heap Máximo.
    """

    maior = raiz

    filho_esquerdo = (2 * raiz) + 1

    filho_direito = (2 * raiz) + 2

    if filho_esquerdo < tamanho:

        comparacoes[0] += 1

        if vetor[filho_esquerdo] > vetor[maior]:

            maior = filho_esquerdo

    if filho_direito < tamanho:

        comparacoes[0] += 1

        if vetor[filho_direito] > vetor[maior]:

            maior = filho_direito

    if maior != raiz:

        vetor[raiz], vetor[maior] = (
            vetor[maior],
            vetor[raiz]
        )

        trocas[0] += 1

        construir_heap(
            vetor,
            tamanho,
            maior,
            comparacoes,
            trocas
        )