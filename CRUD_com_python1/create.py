import psycopg2

conn = psycopg2.connect(
            host = 'localhost',
            database = 'telefonia',
            user = 'postgres',
            password = 'root'
)

cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS public. "AGENDA"
               (
                   id INTEGER NOT NULL,
                   nome TEXT COLLATE pg_catalog."default" NOT NULL,
                   telefone CHAR(12) COLLATE pg_catalog."default" NOT NULL
                )
                TABLESPACE pg_default;
                ALTER TABLE public."AGENDA"
                    OWNER to postgres;
                    ''')

cursor.execute('''INSERT INTO public."AGENDA" (id, nome, telefone) 
               VALUES (1, 'teste 1', '01204912939')''')

cursor.execute('''INSERT INTO public."AGENDA" (id, nome, telefone)
               VALUES (2, 'teste 2', '21009391298')''')

conn.commit()

cursor.execute('''SELECT id, nome, telefone FROM public."AGENDA";''')

rows = cursor.fetchall()
for row in rows:
    print(f"ID: {row[0]}, Nome: {row[1]}, Telefone: {row[2]}")
    

cursor.close()
conn.close()