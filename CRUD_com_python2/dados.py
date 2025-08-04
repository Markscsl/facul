import psycopg2
from faker import Faker
from conexao import conn

fake = Faker('pt_BR')

cursor = conn.cursor()

for i in range(10):
    nome = fake.word()
    preco = round(fake.random_number(digits = 5) / 100, 2)
    cursor.execute('''INSERT INTO Produto (nome, preco) VALUES (%s, %s)''', (nome, preco))
    
conn.commit()
print("Dados inseridos com sucesso.")
conn.close()
    
