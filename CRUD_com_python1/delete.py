import psycopg2

conn = psycopg2.connect(
        host = 'localhost',
        database = 'telefonia',
        user = 'postgres',
        password = 'root'
)

cursor = conn.cursor()

cursor.execute('''DELETE FROM public."AGENDA" WHERE id = 2;''')
conn.commit()

cursor.execute('''SELECT id, nome, telefone FROM public."AGENDA";''')

rows = cursor.fetchall()

for row in rows:
    print(f"ID: {row[0]}, Nome: {row[1]}, Telefone {row[2]}")
    
conn.close()
cursor.close()