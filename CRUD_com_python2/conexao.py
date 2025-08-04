import psycopg2

conn = psycopg2.connect(
        database = 'loja',
        user = 'postgres',
        host = 'localhost',
        password = 'root',
        port = '5432'
)

print("Conexão com banco realizada com sucesso!")

