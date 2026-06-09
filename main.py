import tkinter as tk
from tkinter import messagebox, ttk

# --- SEU BACKEND (Mantendo suas listas originais) ---
lista_alunos = ["João", "Maria", "Pedro", "Ana", "Lucas"]
lista_notas1 = [8.5, 9.0, 7.5, 6.0, 8.0]
lista_notas2 = [7.0, 8.5, 6.5, 5.0, 7.0]
lista_notas3 = [9.0, 8.0, 7.0, 6.5, 8.5]
lista_notas4 = [8.0, 9.5, 7.5, 6.0, 8.0]


# --- FUNÇÕES ADAPTADAS PARA A INTERFACE GRÁFICA ---

def cadastrar_aluno_gui():
# Pegando os dados digitados nas caixas de texto-
    nome = entry_nome.get().strip().title()
    
    if not nome:
        messagebox.showerror("Erro", "O nome do aluno não pode estar vazio!")
        return
        
    try:
        n1 = float(entry_n1.get())
        n2 = float(entry_n2.get())
        n3 = float(entry_n3.get())
        n4 = float(entry_n4.get())
        
        # Salvando nas suas listas originais
        lista_alunos.append(nome)
        lista_notas1.append(n1)
        lista_notas2.append(n2)
        lista_notas3.append(n3)
        lista_notas4.append(n4)
        
        messagebox.showinfo("Sucesso", f"Notas de {nome} cadastradas!")
        limpar_campos_cadastro()
        atualizar_tabela() # Atualiza a tabela visual na hora!
        
    except ValueError:
        messagebox.showerror("Erro", "Por favor, digite apenas números válidos nas notas.")

def consultar_boletim_gui():
    nome = entry_busca.get().strip().title()
    if nome in lista_alunos:
        index = lista_alunos.index(nome)
        n1 = lista_notas1[index]
        n2 = lista_notas2[index]
        n3 = lista_notas2[index]
        n4 = lista_notas4[index]
        media = (n1 + n2 + n3 + n4) / 4
        
        texto_boletim = (f"Nota 1: {n1}\n"
                         f"Nota 2: {n2}\n"
                         f"Nota 3: {n3}\n"
                         f"Nota 4: {n4}\n"
                         f"Média: {media:.2f}")
        
        messagebox.showinfo(f"Boletim de {nome}", texto_boletim)
    else:
        messagebox.showwarning("Não encontrado", f"Aluno {nome} não encontrado.")

def atualizar_tabela():
    # Limpa a tabela visual para não duplicar os dados
    for linha in tabela.get_children():
        tabela.delete(linha)
        
    # Preenche a tabela com os dados atualizados das suas listas
    for i in range(len(lista_alunos)):
        nome = lista_alunos[i]
        n1 = lista_notas1[i]
        n2 = lista_notas2[i]
        n3 = lista_notas3[i]
        n4 = lista_notas4[i]
        media = (n1 + n2 + n3 + n4) / 4
        
        tabela.insert("", "end", values=(nome, n1, n2, n3, n4, f"{media:.2f}"))

def limpar_campos_cadastro():
    entry_nome.delete(0, tk.END)
    entry_n1.delete(0, tk.END)
    entry_n2.delete(0, tk.END)
    entry_n3.delete(0, tk.END)
    entry_n4.delete(0, tk.END)


# --- CONSTRUÇÃO DA JANELA PRINCIPAL ---
janela = tk.Tk()
janela.title("Sistema de Cadastro de Notas")
janela.geometry("650x550")

# --- FRAME 1: FORMULÁRIO DE CADASTRO ---
frame_cadastro = tk.LabelFrame(janela, text=" Cadastrar Novo Aluno ", padx=10, pady=10)
frame_cadastro.pack(fill="x", padx=15, pady=10)

# Componentes de texto e entrada organizados por linha (row) e coluna (column)
tk.Label(frame_cadastro, text="Nome:").grid(row=0, column=0, sticky="w")
entry_nome = tk.Entry(frame_cadastro, width=25)
entry_nome.grid(row=0, column=1, columnspan=3, pady=5, sticky="w")

tk.Label(frame_cadastro, text="Nota 1:").grid(row=1, column=0)
entry_n1 = tk.Entry(frame_cadastro, width=5)
entry_n1.grid(row=1, column=1, padx=5)

tk.Label(frame_cadastro, text="Nota 2:").grid(row=1, column=2)
entry_n2 = tk.Entry(frame_cadastro, width=5)
entry_n2.grid(row=1, column=3, padx=5)

tk.Label(frame_cadastro, text="Nota 3:").grid(row=1, column=4)
entry_n3 = tk.Entry(frame_cadastro, width=5)
entry_n3.grid(row=1, column=5, padx=5)

tk.Label(frame_cadastro, text="Nota 4:").grid(row=1, column=6)
entry_n4 = tk.Entry(frame_cadastro, width=5)
entry_n4.grid(row=1, column=7, padx=5)

btn_cadastrar = tk.Button(frame_cadastro, text="Cadastrar Notas", command=cadastrar_aluno_gui, bg="#4CAF50", fg="white")
btn_cadastrar.grid(row=2, column=0, columnspan=8, pady=10, sticky="we")


# --- FRAME 2: BUSCA DE ALUNO ---
frame_busca = tk.LabelFrame(janela, text=" Consultar Boletim Individual ", padx=10, pady=10)
frame_busca.pack(fill="x", padx=15, pady=5)

tk.Label(frame_busca, text="Nome do Aluno:").pack(side="left", padx=5)
entry_busca = tk.Entry(frame_busca, width=20)
entry_busca.pack(side="left", padx=5)

btn_buscar = tk.Button(frame_busca, text="Buscar", command=consultar_boletim_gui)
btn_buscar.pack(side="left", padx=5)


# --- FRAME 3: TABELA COM TODOS OS ALUNOS ---
frame_tabela = tk.LabelFrame(janela, text=" Relatório Geral / Boletim de Todos ", padx=10, pady=10)
frame_tabela.pack(fill="both", expand=True, padx=15, pady=10)

# Configurando as colunas da tabela visual (Treeview)
colunas = ("Nome", "Nota 1", "Nota 2", "Nota 3", "Nota 4", "Média")
tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings")

for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=80, anchor="center")

tabela.pack(fill="both", expand=True)

# Alimentar a tabela pela primeira vez ao abrir o programa
atualizar_tabela()

# Inicia o loop principal da janela para ela ficar aberta
janela.mainloop()