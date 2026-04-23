import pandas as pd
import os

#Leitura do arquivo transformado
arquivo_transformado = 'data/processed/dados_limpos.csv'

df_final = pd.read_csv(arquivo_transformado, sep=',')

#Caminho onde o arquivo final será salvo
caminho_final = 'banco/dados_final.csv'

#Salvar o dataframe final em um novo arquivo csv
df_final.to_csv(caminho_final, index=False)

print(f"Arquivo final salvo em: {caminho_final}")