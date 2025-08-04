import sqlite3

class Livro:
    def __init__(self, titulo, autor, preco):
        self.titulo = titulo
        self.autor = autor
        self.preco = preco
        
class Cliente:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
        
class Pedido:
    def __init__(self, cliente_id, livro_id, quantidade, data_pedido):
        self.clientes_id = cliente_id
        self.livro_id = livro_id
        self.quantidade = quantidade
        self.data_pedido = data_pedido
        
        
def conectar_banco(nome_banco):
    conexao = sqlite3.connect(nome_banco)
    return conexao

def criar_tabelas(conexao):
    cursor = conexao.cursor()
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS Livros(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        titulo TEXT NOT NULL,
                        autor TEXT NOT NULL, 
                        preco REAL NOT NULL)''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS Clientes(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nome TEXT NOT NULL,
                        email TEXT NOT NULL)''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS Pedidos(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        clientes_id INTEGER NOT NULL,
                        livro_id INTEGER NOT NULL,
                        quantidade INTEGER NOT NULL,
                        data_pedido TEXT NOT NULL,
                        FOREIGN KEY (clientes_id) REFERENCES Cliente(id),
                        FOREIGN KEY (livro_id) REFERENCES Livro(id))''')
    
    conexao.commit()
    
def inserir_livros(conexao):
    cursor = conexao.cursor()
    
    livros = [Livro('Python para Iniciantes', 'João Silva', 49.90),
              Livro('Aprendendo SQL', 'Maria Oliveira', 59.90),
              Livro('Desenvolvimento Web com Django', 'Carlos Souza', 89.90)]
    
    clientes = [Cliente('Ana Paula', 'ana@example.com'),
                Cliente('Bruno Lima', 'bruno@example.com'),
                Cliente('Carla Dias', 'carla@example.com')]
    
    pedidos = [Pedido(1, 1, 2, '2023-10-01'),
               Pedido(2, 2, 1, '2023-10-02'),
               Pedido(3, 3, 1, '2023-10-03')]
    
    for livro in livros:
        cursor.execute('INSERT INTO Livros (titulo, autor, preco) VALUES (:titulo, :autor, :preco)', 
                       vars(livro))
        
    for cliente in clientes:
        cursor.execute('INSERT INTO Clientes (nome, email) VALUES (:nome, :email)',
                       vars(cliente))
    
    for pedido in pedidos:
        cursor.execute('INSERT INTO Pedidos (clientes_id, livro_id, quantidade, data_pedido) VALUES (:clientes_id, :livro_id, :quantidade, :data_pedido)', vars(pedido))
        
    conexao.commit()
    
def exibir_pedidos(conexao):
    cursor = conexao.cursor()
    
    query = '''SELECT Pedidos.id, Clientes.nome, Livros.titulo, Pedidos.quantidade, Pedidos.data_pedido FROM Pedidos JOIN Clientes ON Pedidos.clientes_id = Clientes_id JOIN Livros ON Pedidos.livro_id = Livros.id'''
    
    cursor.execute(query)
    pedidos = cursor.fetchall()
    print('Pedidos: ')
    
    for pedido in pedidos:
        print(pedido)
        
if __name__ == '__main__':
    conexao = conectar_banco('livraria.db')
    criar_tabelas(conexao)
    inserir_livros(conexao)
    exibir_pedidos(conexao)
    conexao.close()