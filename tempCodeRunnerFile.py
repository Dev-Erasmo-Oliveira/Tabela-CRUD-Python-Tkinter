# Importando tkinter
from cgitb import text
from tkinter import *
from tkinter import font

#Importando calendario
from tkcalendar import Calendar, DateEntry
import locale

# Define o idioma do sistema (português do Brasil)
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

# Cores 
co0 = "#f0f3f5"  # Preta
co1 = "#feffff"  # branca
co2 = "#4fa882"  # verde
co3 = "#38576b"  # valor
co4 = "#403d3d"   # letra
co5 = "#e06636"   # - profit
co6 = "#038cfc"   # azul
co7 = "#ef5350"   # vermelha
co8 = "#263238"   # + verde
co9 = "#e9edf5"   # sky blue

# Criando Janela tkinter

janela = Tk()
janela.title("")
janela.geometry('1043x453')
janela.configure(background=co9)
janela.resizable(width=False, height=False)

# Dividindo a tela da janela
frame_cima = Frame(janela, width=310, height=50, background=co2, relief='flat')
frame_cima.grid(row=0, column=0)

frame_baixo = Frame(janela, width=310, height=403, background=co1, relief='flat')
frame_baixo.grid(row=1, column=0, sticky=NSEW, padx=0, pady=1)

frame_direita = Frame(janela, width=588, height=403, background=co1, relief='flat')
frame_direita.grid(row=0, column=1, rowspan=2, padx=1, pady=0, sticky=NSEW)

# Label de Cima
app_nome = Label(frame_cima, text="Agendamento de Consulta", anchor=NW, font=('Ivy 13 bold') ,background=co2, fg=co1, relief='flat')
app_nome.place(x=10, y=20)

#Configurando Frame baixo

#Nome
l_nome = Label(frame_baixo, text="Nome do Paciente *", anchor=NW, font=('Ivy 10 bold') ,background=co1, fg=co4, relief='flat')
l_nome.place(x=10, y=10)
entry_nome = Entry(frame_baixo, width=45, justify='left', relief='solid')
entry_nome.place(x=13, y=40)

#Email
l_email = Label(frame_baixo, text="E-mail *", anchor=NW, font=('Ivy 10 bold') ,background=co1, fg=co4, relief='flat')
l_email.place(x=10, y=70)
entry_email = Entry(frame_baixo, width=45, justify='left', relief='solid')
entry_email.place(x=13, y=100)

#Telefone
l_telefone = Label(frame_baixo, text="Telefone *", anchor=NW, font=('Ivy 10 bold') ,background=co1, fg=co4, relief='flat')
l_telefone.place(x=10, y=130)
entry_telefone = Entry(frame_baixo, width=45, justify='left', relief='solid')
entry_telefone.place(x=13, y=160)

# Data da consulta
l_calendar = Label(frame_baixo, text="Data da Consulta *", anchor=NW, font=('Ivy 10 bold') ,background=co1, fg=co4, relief='flat')
l_calendar.place(x=10, y=190)
entry_calendar = DateEntry(frame_baixo, width=15, bg='darkblue', foreground='white', borderwidth=2, locale='pt_BR', date_pattern='dd/mm/yyyy')
entry_calendar.place(x=13, y=220)

#Gravidade da consulta
l_gravidade = Label(frame_baixo, text="Gravidade da Consulta*", anchor=NW, font=('Ivy 10 bold') ,background=co1, fg=co4, relief='flat')
l_gravidade.place(x=157, y=190)
entry_gravidade = Entry(frame_baixo, width=22, justify='left', relief='solid')
entry_gravidade.place(x=160, y=220)

#Especialidade desejada
l_especialidade = Label(frame_baixo, text="Especialidade Desejada *", anchor=NW, font=('Ivy 10 bold') ,background=co1, fg=co4, relief='flat')
l_especialidade.place(x=13, y=260)
entry_especialidade = Entry(frame_baixo, width=45, justify='left', relief='solid')
entry_especialidade.place(x=13, y=290)

# Criando os botões

# Inserir
button_inserir = Button(frame_baixo, text="Inserir", width=10, font=('Ivy 9 bold') ,background=co6, fg=co1, relief='raised', overrelief='ridge')
button_inserir.place(x=15, y=340)

# Atualizar
button_atualizar = Button(frame_baixo, text="Atualizar", width=10, font=('Ivy 9 bold') ,background=co2, fg=co1, relief='raised', overrelief='ridge')
button_atualizar.place(x=105,y=340)

# Deletar
button_deletar = Button(frame_baixo, text="Deletar", width=10, font=('Ivy 9 bold') ,background=co7, fg=co1, relief='raised', overrelief='ridge')
button_deletar.place(x=195, y=340)





janela.mainloop()