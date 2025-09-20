import sqlite3
import pandas as pd

DATABASE = ':memory:'
TABLENAME = "vendas1"
CREATE_TABLE = f'''
    CREATE TABLE {TABLENAME} (
        id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
        data_venda DATE,
        produto TEXT,
        categoria TEXT,
        valor_venda REAL
    )'''
INSERT_DATA = f'''
    INSERT INTO {TABLENAME} (data_venda, produto, categoria, valor_venda) 
    VALUES (?, ?, ?, ?)'''

# Conexão global para uso do aplicativo
conn = sqlite3.connect(DATABASE)

def setup():
    if not inited():
        create_table()
        populate()

def inited():
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?", 
            (TABLENAME,))
        if cursor.fetchone():
            return True
    except sqlite3.Error as e:
        print(f'Erro ao verificar o banco de dados: {e}')
    return False

def create_table():
    print(f'Criando a tabela: {TABLENAME}.')
    cursor = conn.cursor()
    cursor.execute(CREATE_TABLE)
    conn.commit()

def populate():
    print('Adicionando registros...')
    data = [('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
            ('2023-01-05', 'Produto B', 'Roupas', 350.00),
            ('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
            ('2023-03-15', 'Produto D', 'Livros', 200.00),
            ('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
            ('2023-04-02', 'Produto F', 'Roupas', 400.00),
            ('2023-05-05', 'Produto G', 'Livros', 150.00),
            ('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
            ('2023-07-20', 'Produto I', 'Roupas', 600.00),
            ('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
            ('2023-09-30', 'Produto K', 'Livros', 300.00),
            ('2023-10-05', 'Produto L', 'Roupas', 450.00),
            ('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
            ('2023-12-20', 'Produto N', 'Livros', 250.00)]
    cursor = conn.cursor()
    cursor.executemany(INSERT_DATA, data)
    conn.commit()

def select_all():
    return pd.read_sql('SELECT * FROM vendas1', conn)
