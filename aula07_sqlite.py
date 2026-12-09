import sqlite3

import pandas as pd
# 1. Conectar (ou criar automaticamente) o banco SQLite:​

conexao = sqlite3.connect('vendas_online.db')
# 2. Lê os CSVs e salva como tabelas no SQLite​

pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace', index=False)

pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace', index=False)

pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace', index=False)

print('Banco atualizado com clientes, pedidos e produtos!')

query = '''

    SELECT c.nome, p.data_pedido, p.valor_total

    FROM clientes c

    JOIN pedidos p ON c.id_cliente = p.id_cliente

'''

df_resultado = pd.read_sql_query(query, conexao)

print(df_resultado.head())

#Saída esperada (primeiras linhas):
#0: Ana Silva | 2024-01-10 | 1250.00   •   1: Eva Souza | 2024-01-11 | 4500.00

# 1. Clientes vem do banco SQLite | Pedidos vem direto do CSV​

df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)

df_pedidos  = pd.read_csv('vendas_pedidos.csv')

# 2. Unindo os dois DataFrames pela coluna em comum 'id_cliente'

df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner', suffixes=('_cliente', 'produto'))

print("\nrelatório com merge:")

print(df_unido[['nome', 'data_pedido', 'valor_total']].head())

# Jeito mais curto:
df_produtos = pd.read_csv('vendas_produtos.csv') # ou pd.read_sql_query('SELECT * FROM prod

#2 merge:resultado anterior + produtos
df_unido = pd.merge (df_unido, df_produtos, on='id_produto', how='inner' , suffixes=('_cliente' , 'produto'))

print(df_unido[['nome_cliente','nome_produto','valor_total']].head())

# jeito mas fácil:
query_3_tabelas = '''
    SELECT c.nome, p.data_pedido, p.valor_total

    FROM clientes c

    JOIN pedidos p ON c.id_cliente = p.id_cliente
'''
df_3_tables = pd.read_sql_query(query_3_tabelas,conexao)
print("\nRelatório 3 tabelas (SQlite):")
print(df_3_tables)
# Desafio 1
# Clientes com pedidos acima de R$1000,00
query_1000 = '''
    SELECT c.nome, p.data_pedido, p.valor_total
    FROM  pedidos p
    JOIN clientes c ON p.id_cliente = c.id_cliente
    WHERE p.valor_total > 1000
    ORDER BY p.valor_total DESC;
    '''
    df_maior_1000 = pd.read_sql_query(query_1000, conexao)
print("\nResultado de pedidos acima de 1.000,00:")
print(df_maior_1000)

    # Desafio 2

    # Top Clientes por total gasto

query_total_gasto= '''
    SELECT c.nome SUM(p.valor_total) AS total_gasto
    FROM pedidos p 
    JOIN clientes c ON p.id_cliente = c.id_cliente
    GROUP BY c.nome
    ORDER BY total_gasto DESC
    LIMIT 5;
    '''

   # DESAFIO 3
   #FATURAMENto por categoria
   query_faturamento = '''
    SELECT pr.categoria SUM(P.Valor_total) AS faturamento
    FROM Pedidos p 
    JOIN produtos ON p._ON p.id_produto = pr.id_produto
    GROUP BY pr.categoria
    ORDER BY faturamento DESC;
'''

df_faturamento_categoria = pd.read_sql_query(query_faturamento, conexao)
print("\nResultado de faturamento por categoria")
print(df_faturamento_categoria)




    
    

