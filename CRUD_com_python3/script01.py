import psycopg2
from psycopg2 import Error
from faker import Faker

class AppDB:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.connect_to_db()
        
    def connect_to_db(self):
        try:
            self.conn = psycopg2.connect(
                            database = 'lojadb',
                            user = 'postgres',
                            password = 'root',
                            host = 'localhost',
                            port = '5432'
            )
            
            self.cursor = self.conn.cursor()
            print("Conexão com o Banco de Dados aberta com sucesso.")
        except(Exception, Error) as error:
            print("Falha ao se conectar ao Banco de Dados.", error)
            
            
    def selecionar_dados(self):
        try:
            self.cursor.execute("SELECT * FROM Produto")
            registros = self.cursor.fetchall()
            return registros
        except(Exception, Error) as error:
            print("Erro ao selecionar dados.", error)
            return[]
        
    def inserir_dados(self, nome, preco):
        try:
            self.cursor.execute('''INSERT INTO Produto (nome, preco) VALUES (%s, %s)''', (nome, preco))
            self.conn.commit()
            print("Inserção realizada com sucesso.")
        except (Exception, Error) as error:
            print("Erro na inserção de dados.", error)
            
            
    def atualizar_dados(self, codigo, nome, preco):
        try:
            self.cursor.execute('''UPDATE Produto SET nome = %s, preco = %s, WHERE codigo = %s''', (nome, preco, codigo))
            self.conn.commit()
            print("Atualização realizada com sucesso.")
        except(Exception, Error) as error:
            print("Falha na atualização dos dados.", error)
            
    def excluir_dados(self, codigo, nome, preco):
        try:
            self.cursor.execute('''DELETE FROM Produto WHERE codigo = %s''', (codigo))
            self.conn.commit()
            print("Exclusão realizada com sucesso.")
        except (Exception, Error) as error:
            print("Falha na exclusão dos dados.", error)
            
            
app_db = AppDB()
fake = Faker('pt_BR')

for i in range(10):
    nome = fake.word()
    preco = round(fake.random_number(digits = 5) / 100, 2)
    app_db.inserir_dados(nome, preco)
