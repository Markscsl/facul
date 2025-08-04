import sqlite3 as connector

try:
    # Abertura de conexão e aquisição de cursor
    conexao = connector.connect("meu_banco3.db")
    cursor = conexao.cursor()
    
    # Execução de um comando: SELECT... CREATE ...
    comando = '''CREATE TABLE Veiculo(
                    placa CHARACTER(7) NOT NULL,
                    ano INTEGER NOT NULL,
                    cor TEXT NOT NULL,
                    proprietario INTEGER NOT NULL,
                    marca INTEGER NOT NULL,
                    PRIMARY KEY(placa),
                    FOREIGN KEY(proprietario) REFERENCES Pessoa(cpf),
                    FOREIGN KEY(marca) REFERENCES Marca(id)
                    );''' 
                    
    cursor.execute(comando)
    
    # Efetivação do comando
    conexao.commit()
    
except connector.DatabaseError as erro:
    print("Erro de banco de dados.", erro)
    
finally:
    if conexao:
        # Fechamento das conexões
        cursor.close()
        conexao.close()