import sqlite3, pandas as pd, numpy as np, matplotlib.pyplot as plt
# 1. Conecta no banco de dados
conexao = sqlite3.connect('vendas_online.db')

df_pedidos = pd.read_sql_query('SELECT * FROM pedidos', conexao)

# 2. Converte a coluna 'preco' (Series) para Array NumPy​

valores_array= df_pedidos['valor_total'].to_numpy()
print(type(valores_array), '-> Total:', len(valores_array))

media   = np.mean(valores_array)

mediana = np.median(valores_array)

distancia = (media - mediana) / mediana

print(f'Média:     R$ {media:.2f}')

print(f'Mediana:   R$ {mediana:.2f}')

print(f'Distância: R$ {distancia * 100:.2f}%')

if abs(distancia) <= 0.10:    # Até 10%​

    print('A média é confiável!')
elif abs(distancia) < 0.25: 
          # Entre 10% e 25%​

    print('Influência moderada de valores extremos.')
else:                      
       # 25% ou mais​

    print('Média não confiavel! Use a mediana como referência. ')

#plotagem do gráfico: Histograma

    plt.hist(valores_array, bins=20, color='#008080', edgecolor='white')
    #Teste mudar o valor de bins para 10 ou 30 para ver a diferenca

plt.title('Distribuição dos Preços dos Produtos')

plt.xlabel('Preço (R$)')

plt.ylabel('Quantidade de Produtos')

plt.show()