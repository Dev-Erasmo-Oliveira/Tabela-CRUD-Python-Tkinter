# Importando SQLite
import sqlite3 as lite

# Criando a conxão com o banco
conexao = lite.connect('dados.db')

# Criando tabela
with conexao:
    cursor = conexao.cursor()
    cursor.execute('CREATE TABLE Formulario(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, email TEXT, telefone TEXT, dia_consul DATE, gravidade_consul TEXT, especialidade TEXT)')
