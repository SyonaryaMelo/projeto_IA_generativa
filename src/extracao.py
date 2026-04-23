import pandas as pd

#caminho do arquivo
arquivo = 'data/raw/dados_bruto.csv'

#leitura do arquivo csv
clientes = pd.read_csv(arquivo, sep=',')

#exibição das primeiras linhas do dataframe
print(clientes.head())