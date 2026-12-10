import pandas as pd
dados = pd.read_csv('dados/DSL-StrongPasswordData.csv')
s002 = dados[dados["subject"] == "s002"]
s002_numeros = s002[dados.columns[3:]]

treino = s002_numeros.iloc[:200]
teste = s002_numeros.iloc[200:]

perfil = treino.mean()
print(perfil)