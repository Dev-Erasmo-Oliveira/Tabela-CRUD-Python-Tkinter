# ============================================================
# IMPORTAÇÕES
# ============================================================

import locale
from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets import DateEntry

# Views
from view import *

# Configuração de localidade (calendário em pt-BR)
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')


# ============================================================
# CONFIGURAÇÃO DA JANELA PRINCIPAL
# ============================================================

janela = ttk.Window(themename="flatly")
janela.title("Agendamento de Consulta")
janela.geometry('1040x600')
janela.resizable(width=False, height=False)


# ============================================================
# PALETA DE CORES
# ============================================================

co1 = "#ffffff"
co2 = "#4fa882"
co4 = "#403d3d"
co6 = "#038cfc"
co7 = "#ef5350"


# ============================================================
# FRAMES
# ============================================================

frame_cima = ttk.Frame(janela, width=310, height=50, bootstyle="success")
frame_cima.grid(row=0, column=0)

frame_baixo = ttk.Frame(janela, width=310, height=440, bootstyle="light")
frame_baixo.grid(row=1, column=0, sticky=NSEW, padx=0, pady=1)

frame_direita = ttk.Frame(janela, width=588, height=403, bootstyle="light")
frame_direita.grid(row=0, column=1, rowspan=2, padx=1, pady=0, sticky=NSEW)


# ============================================================
# CABEÇALHO
# ============================================================

app_nome = ttk.Label(
    frame_cima,
    text="Agendamento de Consulta",
    anchor=NW,
    font=('Ivy', 13, 'bold'),
    bootstyle="inverse-success"
)
app_nome.place(x=10, y=12)


# ============================================================
# VARIÁVEL GLOBAL
# ============================================================

global tree


# ============================================================
# FUNÇÕES PRINCIPAIS (CRUD)
# ============================================================

# Inserir novo registro
def inserir():
    nome = entry_nome.get()
    email = entry_email.get()
    telefone = entry_telefone.get()
    data = entry_calendar.entry.get()
    gravidade = entry_gravidade.get()
    especialidade = entry_especialidade.get()

    lista = [nome, email, telefone, data, gravidade, especialidade]

    if nome == '':
        messagebox.showerror('Erro', 'O nome não pode estar vazio.')
    else:
        inserir_dados(lista)
        messagebox.showinfo('Sucesso', 'Dados cadastrados com sucesso!')

        # Limpar campos após inserção
        entry_nome.delete(0, 'end')
        entry_email.delete(0, 'end')
        entry_telefone.delete(0, 'end')
        entry_calendar.entry.delete(0, 'end')
        entry_gravidade.delete(0, 'end')
        entry_especialidade.delete(0, 'end')

    # Atualizar tabela
    for widget in frame_direita.winfo_children():
        widget.destroy()
    mostrar_dados()


# Atualizar registro existente
def atualizar():
    try:
        treev_dados = tree.focus()
        treev_dicionario = tree.item(treev_dados)
        tree_lista = treev_dicionario['values']
        valor_id = tree_lista[0]

        # Preencher os campos com dados selecionados
        entry_nome.delete(0, 'end')
        entry_email.delete(0, 'end')
        entry_telefone.delete(0, 'end')
        entry_calendar.entry.delete(0, 'end')
        entry_gravidade.delete(0, 'end')
        entry_especialidade.delete(0, 'end')

        entry_nome.insert(0, tree_lista[1])
        entry_email.insert(0, tree_lista[2])
        entry_telefone.insert(0, tree_lista[3])
        entry_calendar.entry.insert(0, tree_lista[4])
        entry_gravidade.insert(0, tree_lista[5])
        entry_especialidade.insert(0, tree_lista[6])

        # Função interna para confirmar atualização
        def update():
            nome = entry_nome.get()
            email = entry_email.get()
            telefone = entry_telefone.get()
            data = entry_calendar.entry.get()
            gravidade = entry_gravidade.get()
            especialidade = entry_especialidade.get()

            lista = [nome, email, telefone, data, gravidade, especialidade, valor_id]

            if nome == '':
                messagebox.showerror('Erro', 'O nome não pode estar vazio.')
            else:
                atualizar_dados(lista)
                messagebox.showinfo('Sucesso', 'Os dados foram atualizados com sucesso!')

                # Limpar campos após atualização
                entry_nome.delete(0, 'end')
                entry_email.delete(0, 'end')
                entry_telefone.delete(0, 'end')
                entry_calendar.entry.delete(0, 'end')
                entry_gravidade.delete(0, 'end')
                entry_especialidade.delete(0, 'end')

            # Atualizar tabela
            for widget in frame_direita.winfo_children():
                widget.destroy()
            mostrar_tabela()

        # Botão para confirmar atualização
        button_confirmar = ttk.Button(
            frame_baixo,
            command=update,
            text="Confirmar",
            width=10,
            bootstyle="success-outline"
        )
        button_confirmar.place(x=105, y=380)

        mostrar_dados()

    except IndexError:
        messagebox.showerror('Erro', 'Selecione um dos dados na tabela!')


# Deletar registro
def deletar():
    try:
        treev_dados = tree.focus()
        treev_dicionario = tree.item(treev_dados)
        tree_lista = treev_dicionario['values']
        valor_id = [tree_lista[0]]

        deletar_dados(valor_id)
        messagebox.showinfo('Sucesso', 'Os dados foram deletados com sucesso!')

        for widget in frame_direita.winfo_children():
            widget.destroy()

        mostrar_tabela()

    except IndexError:
        messagebox.showerror('Erro', 'Selecione um dos dados na tabela!')


# ============================================================
# CAMPOS DO FORMULÁRIO
# ============================================================

# Nome
ttk.Label(frame_baixo, text="Nome do Paciente *", font=('Ivy', 10, 'bold'),
          bootstyle="inverse-light").place(x=10, y=10)
entry_nome = ttk.Entry(frame_baixo, width=45)
entry_nome.place(x=13, y=40)

# E-mail
ttk.Label(frame_baixo, text="E-mail *", font=('Ivy', 10, 'bold'),
          bootstyle="inverse-light").place(x=10, y=70)
entry_email = ttk.Entry(frame_baixo, width=45)
entry_email.place(x=13, y=100)

# Telefone
ttk.Label(frame_baixo, text="Telefone *", font=('Ivy', 10, 'bold'),
          bootstyle="inverse-light").place(x=10, y=130)
entry_telefone = ttk.Entry(frame_baixo, width=45)
entry_telefone.place(x=13, y=160)

# Data da consulta
ttk.Label(frame_baixo, text="Data da Consulta *", font=('Ivy', 10, 'bold'),
          bootstyle="inverse-light").place(x=10, y=190)
entry_calendar = DateEntry(frame_baixo, width=15, bootstyle="info", dateformat="%d/%m/%Y")
entry_calendar.place(x=13, y=220)

# Gravidade
ttk.Label(frame_baixo, text="Gravidade da Consulta *", font=('Ivy', 10, 'bold'),
          bootstyle="inverse-light").place(x=157, y=190)
entry_gravidade = ttk.Entry(frame_baixo, width=22)
entry_gravidade.place(x=160, y=220)

# Especialidade
ttk.Label(frame_baixo, text="Especialidade Desejada *", font=('Ivy', 10, 'bold'),
          bootstyle="inverse-light").place(x=13, y=260)
entry_especialidade = ttk.Entry(frame_baixo, width=45)
entry_especialidade.place(x=13, y=290)


# ============================================================
# BOTÕES DE AÇÃO
# ============================================================

button_inserir = ttk.Button(frame_baixo, command=inserir, text="Inserir", width=10, bootstyle="info-outline")
button_inserir.place(x=15, y=340)

button_atualizar = ttk.Button(frame_baixo, command=atualizar, text="Atualizar", width=10, bootstyle="success-outline")
button_atualizar.place(x=105, y=340)

button_deletar = ttk.Button(frame_baixo, command=deletar, text="Deletar", width=10, bootstyle="danger-outline")
button_deletar.place(x=195, y=340)


# ============================================================
# TABELA (TREEVIEW)
# ============================================================

def mostrar_tabela():
    global tree
    lista = mostrar_dados()

    # Cabeçalho da tabela
    tabela_header = ['ID', 'Nome', 'Email', 'Telefone', 'Data', 'Gravidade', 'Especialidade']

    tree = ttk.Treeview(frame_direita, selectmode='extended', columns=tabela_header, show='headings')

    # Scrollbars
    vsb = ttk.Scrollbar(frame_direita, orient='vertical', command=tree.yview)
    hsb = ttk.Scrollbar(frame_direita, orient='horizontal', command=tree.xview)
    tree.config(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    # Posicionamento
    tree.grid(column=0, row=0, sticky='nsew')
    vsb.grid(column=1, row=0, sticky='ns')
    hsb.grid(column=0, row=1, sticky='ew')
    frame_direita.grid_rowconfigure(0, weight=12)

    # Configuração de colunas
    hd = ['nw', 'nw', 'nw', 'nw', 'nw', 'center', 'center']
    h = [30, 170, 140, 100, 120, 50, 100]
    n = 0

    for col in tabela_header:
        tree.heading(col, text=col.title(), anchor=CENTER)
        tree.column(col, width=h[n], anchor=hd[n])
        n += 1

    # Inserção de dados
    for item in lista:
        tree.insert('', 'end', values=item)


# ============================================================
# EXECUÇÃO DA APLICAÇÃO
# ============================================================

mostrar_tabela()
janela.mainloop()
