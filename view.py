# importando SQLite
import sqlite3 as lite

#Criando conexão
connect = lite.connect('dados.db')


#Inserir Dados
def inserir_dados(i):
    with connect:
        cursor = connect.cursor()
        query = "INSERT INTO Formulario(nome, email, telefone, dia_consul, gravidade_consul, especialidade) VALUES (?, ?, ?, ?, ?, ?)"
        cursor.execute(query, i)
    
# Acessar Dados
def mostrar_dados():
    lista = []
    with connect:
        cursor = connect.cursor()
        query = "SELECT * FROM Formulario"
        cursor.execute(query)
        info = cursor.fetchall()
        
        for i in info:
            lista.append(i)
    return lista
            

# Atualizando Dados
def atualizar_dados(i):  
    with connect:
        cursor = connect.cursor()
        query = "UPDATE Formulario SET nome=?, email=?, telefone=?, dia_consul=?, gravidade_consul=?, especialidade=? WHERE id=?"
        cursor.execute(query, i)



# Deletando Dados
def deletar_dados(i):
    with connect:
        cursor = connect.cursor()
        query = "DELETE FROM Formulario WHERE id=?"
        cursor.execute(query, i)