import sqlite3 as conector
from modelo import Pessoa

#Abertura de conexão e aquisição de cursor

conexao = conector.connect('meu_banco.db')
cursor = conexao.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Pessoa (
        cpf INTEGER PRIMARY KEY,
        nome TEXT NOT NULL,
        data_nascimento TEXT NOT NULL,
        usa_oculos BOOLEAN NOT NULL
    )
''')

#Criação de um objeto Pessoa
pessoa = Pessoa(12345678901, 'João Silva', '1990-01-01', True)
pessoa1 = Pessoa(98765432100, 'Maria Oliveira', '1995-05-05', False)
pessoa2 = Pessoa(12312312312, 'Ana Costa', '1988-08-08', True)
pessoa3 = Pessoa(45645645645, 'Pedro Santos', '1992-02-02', False)

#Definição de um comando com query parameter
comando = '''INSERT INTO Pessoa (cpf, nome, data_nascimento, usa_oculos) VALUES (?, ?, ?, ?)'''
cursor.execute(comando, (pessoa3.cpf, pessoa3.nome, pessoa3.data_nascimento, pessoa3.usa_oculos))

#Efetivação do comando
conexao.commit()

#Fechamento da conexão
cursor.close()
conexao.close()