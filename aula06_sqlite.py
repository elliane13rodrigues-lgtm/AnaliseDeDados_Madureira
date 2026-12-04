import sqlite3

import pandas as pd
# 1. Conectar (ou criar automaticamente) o banco SQLite:​

conexao = sqlite3.connect('vendas_online.db')
# 2. Ler o CSV com Pandas e gravar na tabela 'produtos' do banco:​

df = pd.read_csv('vendas_produtos.csv')

df.to_sql('produtos', conexao, if_exists='replace', index=False)
