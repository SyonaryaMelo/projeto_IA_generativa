import pandas as pd

arquivo = 'data/raw/dados_bruto.csv'

clientes = pd.read_csv(arquivo, sep=',')

#converter nomes para maíusculo

if 'nome' in clientes.columns:
    clientes['nome'] = clientes['nome'].str.upper()

#Remover linhas com valores ausentes
dados_limpos = clientes.dropna()
print(dados_limpos.head())

#Salvar o dataframe limpo em um novo arquivo csv
dados_limpos.to_csv('data/processed/dados_limpos.csv', index=False)