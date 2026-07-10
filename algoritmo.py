import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

# Importando as funções analíticas originais do seu arquivo
from algoritmos import (
    bubble_sort, selection_sort, insertion_sort,
    shell_sort, merge_sort, quick_sort, heap_sort
)

# ==========================================
# GERADORES DE ALGORITMOS (Para Animação)
# ==========================================
def bubble_sort_visual(vetor):
    n = len(vetor)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if vetor[j] > vetor[j + 1]:
                vetor[j], vetor[j + 1] = vetor[j + 1], vetor[j]
                yield vetor 

def selection_sort_visual(vetor):
    n = len(vetor)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            if vetor[j] < vetor[menor]: menor = j
        if menor != i:
            vetor[i], vetor[menor] = vetor[menor], vetor[i]
            yield vetor

def insertion_sort_visual(vetor):
    n = len(vetor)
    for i in range(1, n):
        chave = vetor[i]
        j = i - 1
        while j >= 0 and vetor[j] > chave:
            vetor[j + 1] = vetor[j]
            j -= 1
            yield vetor
        vetor[j + 1] = chave
        yield vetor

def shell_sort_visual(vetor):
    n = len(vetor)
    h = n // 2
    while h > 0:
        for i in range(h, n):
            c = vetor[i]
            j = i
            while j >= h and vetor[j - h] > c:
                vetor[j] = vetor[j - h]
                j -= h
                yield vetor
            vetor[j] = c
            yield vetor
        h //= 2

def quick_sort_visual(vetor, inicio=0, fim=None):
    if fim is None: fim = len(vetor) - 1
    if inicio < fim:
        pivo = vetor[fim]
        i = inicio - 1
        for j in range(inicio, fim):
            if vetor[j] <= pivo:
                i += 1
                vetor[i], vetor[j] = vetor[j], vetor[i]
                yield vetor
        vetor[i + 1], vetor[fim] = vetor[fim], vetor[i + 1]
        yield vetor
        yield from quick_sort_visual(vetor, inicio, i - 1)
        yield from quick_sort_visual(vetor, i + 1, fim)

def heapify(vetor, n, i):
    maior = i
    e = 2 * i + 1
    d = 2 * i + 2
    if e < n and vetor[e] > vetor[maior]: maior = e
    if d < n and vetor[d] > vetor[maior]: maior = d
    if maior != i:
        vetor[i], vetor[maior] = vetor[maior], vetor[i]
        yield vetor
        yield from heapify(vetor, n, maior)

def heap_sort_visual(vetor):
    n = len(vetor)
    for i in range(n // 2 - 1, -1, -1):
        yield from heapify(vetor, n, i)
    for i in range(n - 1, 0, -1):
        vetor[i], vetor[0] = vetor[0], vetor[i]
        yield vetor
        yield from heapify(vetor, i, 0)

def merge_sort_visual(vetor, inicio=0, fim=None):
    if fim is None: fim = len(vetor) - 1
    if inicio < fim:
        meio = (inicio + fim) // 2
        yield from merge_sort_visual(vetor, inicio, meio)
        yield from merge_sort_visual(vetor, meio + 1, fim)
        
        esq = vetor[inicio:meio+1]
        dir = vetor[meio+1:fim+1]
        i = j = 0
        k = inicio
        while i < len(esq) and j < len(dir):
            if esq[i] <= dir[j]:
                vetor[k] = esq[i]
                i += 1
            else:
                vetor[k] = dir[j]
                j += 1
            k += 1
            yield vetor
        while i < len(esq):
            vetor[k] = esq[i]
            i += 1
            k += 1
            yield vetor
        while j < len(dir):
            vetor[k] = dir[j]
            j += 1
            k += 1
            yield vetor


# ==========================================
# INTERFACE GRÁFICA PRINCIPAL
# ==========================================
class AnimacaoCompleta(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Analisador e Visualizador de Ordenação")
        self.geometry("900x650")
        
        self.algoritmos_reais = {
            "Bubble Sort": bubble_sort, "Selection Sort": selection_sort,
            "Insertion Sort": insertion_sort, "Shell Sort": shell_sort,
            "Merge Sort": merge_sort, "Quick Sort": quick_sort, "Heap Sort": heap_sort
        }
        self.algoritmos_visuais = {
            "Bubble Sort": bubble_sort_visual, "Selection Sort": selection_sort_visual,
            "Insertion Sort": insertion_sort_visual, "Shell Sort": shell_sort_visual,
            "Merge Sort": merge_sort_visual, "Quick Sort": quick_sort_visual, "Heap Sort": heap_sort_visual
        }

        self.vetor = []
        self.animando = False
        self.tempo_inicio_animacao = 0
        
        self.criar_interface()
        self.gerar_vetor()

    def criar_interface(self):
        frame_opcoes = tk.Frame(self)
        frame_opcoes.pack(pady=10)

        # LINHA 1: Controles de Parâmetros
        tk.Label(frame_opcoes, text="Algoritmo:").grid(row=0, column=0, padx=5, sticky="w")
        self.combo_algo = ttk.Combobox(frame_opcoes, values=list(self.algoritmos_reais.keys()), state="readonly", width=15)
        self.combo_algo.current(0)
        self.combo_algo.grid(row=0, column=1, padx=5)

        tk.Label(frame_opcoes, text="Tamanho:").grid(row=0, column=2, padx=5, sticky="w")
        self.combo_tamanho = ttk.Combobox(frame_opcoes, values=["10", "20", "40", "80"], state="readonly", width=5)
        self.combo_tamanho.current(0)
        self.combo_tamanho.grid(row=0, column=3, padx=5)

        tk.Label(frame_opcoes, text="Cenário:").grid(row=0, column=4, padx=5, sticky="w")
        self.combo_cenario = ttk.Combobox(frame_opcoes, values=["Aleatório", "Ordenado", "Inversamente", "Quase Ordenado"], state="readonly", width=15)
        self.combo_cenario.current(0)
        self.combo_cenario.grid(row=0, column=5, padx=5)

        tk.Label(frame_opcoes, text="Visual:").grid(row=0, column=6, padx=5, sticky="w")
        self.combo_visual = ttk.Combobox(frame_opcoes, values=["Bonecos", "Formas (Barras)", "Números"], state="readonly", width=12)
        self.combo_visual.current(0)
        self.combo_visual.grid(row=0, column=7, padx=5)

        # LINHA 2: Botões
        frame_botoes = tk.Frame(self)
        frame_botoes.pack(pady=5)
        
        self.btn_gerar = tk.Button(frame_botoes, text="Gerar Cenário", bg="#2196F3", fg="white", font=("Arial", 10, "bold"), command=self.gerar_vetor)
        self.btn_gerar.pack(side=tk.LEFT, padx=10)
        
        self.btn_ordenar = tk.Button(frame_botoes, text="Ordenar e Medir", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), command=self.iniciar_processo)
        self.btn_ordenar.pack(side=tk.LEFT, padx=10)

        # LINHA 3: Resultados Analíticos
        frame_resultados = tk.LabelFrame(self, text="Métricas de Desempenho", font=("Arial", 10, "bold"), padx=10, pady=5)
        frame_resultados.pack(pady=10, fill=tk.X, padx=20)
        
        self.lbl_tempo = tk.Label(frame_resultados, text="Tempo Execução: -- s", font=("Arial", 11, "bold"), fg="blue")
        self.lbl_tempo.pack(side=tk.LEFT, expand=True)
        
        self.lbl_comps = tk.Label(frame_resultados, text="Comparações: --", font=("Arial", 11, "bold"), fg="red")
        self.lbl_comps.pack(side=tk.LEFT, expand=True)
        
        self.lbl_trocas = tk.Label(frame_resultados, text="Trocas: --", font=("Arial", 11, "bold"), fg="green")
        self.lbl_trocas.pack(side=tk.LEFT, expand=True)

        self.lbl_tempo_anim = tk.Label(frame_resultados, text="Tempo Visual: -- s", font=("Arial", 11, "bold"), fg="purple")
        self.lbl_tempo_anim.pack(side=tk.LEFT, expand=True)

        # Tela de Animação
        self.canvas = tk.Canvas(self, width=850, height=400, bg="white", relief=tk.GROOVE, bd=2)
        self.canvas.pack(pady=10)

    def gerar_vetor(self):
        tamanho = int(self.combo_tamanho.get())
        cenario = self.combo_cenario.get()
        
        valores_base = [int(20 + (300 / tamanho) * i) for i in range(tamanho)]

        if cenario == "Aleatório":
            random.shuffle(valores_base)
            self.vetor = valores_base
        elif cenario == "Ordenado":
            self.vetor = valores_base
        elif cenario == "Inversamente":
            self.vetor = valores_base[::-1]
        elif cenario == "Quase Ordenado":
            self.vetor = valores_base.copy()
            qtd_trocas = max(1, tamanho // 10)
            for _ in range(qtd_trocas):
                i, j = random.sample(range(tamanho), 2)
                self.vetor[i], self.vetor[j] = self.vetor[j], self.vetor[i]

        # Reseta os textos
        self.lbl_tempo.config(text="Tempo Execução: -- s")
        self.lbl_comps.config(text="Comparações: --")
        self.lbl_trocas.config(text="Trocas: --")
        self.lbl_tempo_anim.config(text="Tempo Visual: -- s")
        self.animando = False
        
        self.desenhar_elementos(self.vetor)

    def desenhar_elementos(self, vetor):
        self.canvas.delete("all")
        estilo = self.combo_visual.get()
        chao = 350
        
        self.canvas.create_line(0, chao, 850, chao, width=3, fill="gray")
        
        largura_espaco = 850 / len(vetor)
        
        for i, valor in enumerate(vetor):
            x_centro = (i * largura_espaco) + (largura_espaco / 2)
            
            if estilo == "Bonecos":
                self.desenhar_boneco(x_centro, valor, chao)
            elif estilo == "Formas (Barras)":
                x0 = i * largura_espaco + 2
                x1 = (i + 1) * largura_espaco - 2
                self.canvas.create_rectangle(x0, chao - valor, x1, chao, fill="blue", outline="black")
            elif estilo == "Números":
                self.canvas.create_text(x_centro, chao - (valor/2), text=str(valor), font=("Arial", 10, "bold"), fill="black")

    def desenhar_boneco(self, x, altura, chao):
        topo_cabeca = chao - altura
        raio = 10
        base_pescoco = topo_cabeca + (raio * 2)
        cintura = chao - 20
        if base_pescoco >= cintura: 
            base_pescoco = cintura - 5
            
        self.canvas.create_oval(x - raio, topo_cabeca, x + raio, base_pescoco, fill="#FFDDC1") 
        self.canvas.create_line(x, base_pescoco, x, cintura, width=2, fill="blue") 
        ombro = base_pescoco + 10
        self.canvas.create_line(x - 10, ombro, x + 10, ombro, width=2) 
        self.canvas.create_line(x, cintura, x - 8, chao, width=2) 
        self.canvas.create_line(x, cintura, x + 8, chao, width=2) 

    def iniciar_processo(self):
        nome_algo = self.combo_algo.get()
        
        # 1. Medição Rápida 
        funcao_real = self.algoritmos_reais[nome_algo]
        copia_vetor = self.vetor.copy()
        
        try:
            resultado = funcao_real(copia_vetor) 
            self.lbl_tempo.config(text=f"Tempo Execução: {resultado['tempo']:.6f} s")
            self.lbl_comps.config(text=f"Comparações: {resultado['comparacoes']}")
            self.lbl_trocas.config(text=f"Trocas: {resultado['trocas']}")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao medir com algoritmos.py: {e}")
            return

        # 2. Inicia a Animação Visual
        self.btn_ordenar.config(state=tk.DISABLED)
        self.btn_gerar.config(state=tk.DISABLED)
        
        funcao_visual = self.algoritmos_visuais[nome_algo]
        self.gerador = funcao_visual(self.vetor)
        
        tamanho = int(self.combo_tamanho.get())
        self.velocidade_animacao = 200 if tamanho <= 20 else 50
        
        # Inicia o cronômetro da animação
        self.animando = True
        self.tempo_inicio_animacao = time.time()
        self.atualizar_cronometro()
        
        self.animar()

    def atualizar_cronometro(self):
        if self.animando:
            tempo_decorrido = time.time() - self.tempo_inicio_animacao
            self.lbl_tempo_anim.config(text=f"Tempo Visual: {tempo_decorrido:.2f} s")
            # Atualiza a tela a cada 50ms
            self.after(50, self.atualizar_cronometro)

    def animar(self):
        try:
            estado_atual = next(self.gerador)
            self.desenhar_elementos(estado_atual)
            self.after(self.velocidade_animacao, self.animar)
        except StopIteration:
            self.animando = False # Para o cronômetro
            self.btn_ordenar.config(state=tk.NORMAL)
            self.btn_gerar.config(state=tk.NORMAL)
            messagebox.showinfo("Concluído", "Ordenação finalizada!")

if __name__ == "__main__":
    app = AnimacaoCompleta()
    app.mainloop()