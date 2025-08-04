import psycopg2
import tkinter as tk
from faker import Faker
from tkinter import ttk

class BancoDados:
        
        def __init__(self):
                self.conexao = psycopg2.connect(
                        database = 'biblioteca',
                        host = 'localhost',
                        user = 'postgres',
                        password = 'root',
                        port = '5432'
)
                self.cursor = self.conexao.cursor()
                
        def criar_tabelas(self):
                self.cursor.execute('''CREATE TABLE IF NOT EXISTS Livros(
                        id SERIAL PRIMARY KEY,
                        titulo VARCHAR(255),
                        autor VARCHAR(255),
                        ano_publicacao INTEGER,
                        genero VARCHAR(100));''')
                self.conexao.commit()
        
        def inserir_dados(self, titulo, autor, ano_publicacao, genero):
                self.cursor.execute('''INSERT INTO Livros (titulo, autor, ano_publicacao, genero) VALUES (%s, %s, %s, %s)''',
                                    (titulo, autor, ano_publicacao, genero))
                self.conexao.commit()
                
        def selecionar_dados(self):
                self.cursor.execute('SELECT id, titulo, autor, ano_publicacao, genero FROM Livros')
                return self.cursor.fetchall()
        
fake = Faker()
bd = BancoDados()
bd.criar_tabelas()
for i in range(100):
        bd.inserir_dados(fake.text(max_nb_chars=20), fake.name(), fake.year(), fake.word())
        


class BibliotecaGUI:
        def __init__(self, root, id):
                self.bd = bd
                self.root = root
                self.root.title("Gerenciador de Biblioteca")

                self.tree = ttk.Treeview(root, columns=("ID", "Título", "Autor", "Ano", "Gênero"), show="headings")
                self.tree.heading("ID", text="ID")
                self.tree.heading("Título", text="Título")
                self.tree.heading("Autor", text="Autor")
                self.tree.heading("Ano", text="Ano de Publicação")
                self.tree.heading("Gênero", text="Gênero")
                self.tree.pack()
        
                self.carregar_dados()
        
        def carregar_dados(self):
                registros = self.bd.selecionar_dados()
                for registro in registros:
                        self.tree.insert("", "end", values=registro)

root = tk.Tk()
app_bd = BancoDados()
app_gui = BibliotecaGUI(root, app_bd)
root.mainloop()