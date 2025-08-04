import psycopg2
from conexao import conn

cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS Produto(
                    codigo SERIAL PRIMARY KEY,
                    nome VARCHAR(100) NOT NULL,
                    preco NUMERIC(10, 2) NOT NULL
                    );''')

conn.commit()
print("Tabela criada com sucesso!")
conn.close()