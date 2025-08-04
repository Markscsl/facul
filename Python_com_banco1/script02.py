import sqlite3 as connector

try:
    # Abertura de conexão e aquisição de cursor
    conexao = connector.connect("meu_banco2.db")
    cursor = conexao.cursor()
    
    # Execução de um comando: SELECT... CREATE ...
    comando = '''CREATE TABLE Marca(
                    id INTEGER NOT NULL,
                    nome TEXT NOT NULL,
                    sigla CHARACTER(2) NOT NULL,
                    PRIMARY KEY(id)
                    );'''
                    
    cursor.execute(comando)
    
    # Efetivação do comando
    conexao.commit
    
except connector.DatabaseError as erro:
    print("Erro de banco de dados.", erro)
    
finally:
    if conexao:
        # Fechamento das conexões
        cursor.close()
        conexao.close()