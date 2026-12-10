import pandas as pd

dados = pd.read_csv('dados/DSL-StrongPasswordData.csv')
colunas = dados.columns[3:]

s002 = dados[dados["subject"] == "s002"][colunas]
treino = s002.iloc[:200]
teste = s002.iloc[200:]
perfil = treino.mean()

outros = dados[dados["subject"] != "s002"]
impostores = outros.groupby("subject").head(5)[colunas]
dist_dono = (teste - perfil).abs().sum(axis=1)
dist_impostor = (impostores - perfil).abs().sum(axis=1)

melhor_diferenca = 1
eer = None
for limiar in sorted(list(dist_dono) + list(dist_impostor)):
    dono_barrado = (dist_dono > limiar).mean()
    impostor_aprovado = (dist_impostor <= limiar).mean()
    diferenca = abs(dono_barrado - impostor_aprovado)
    if diferenca < melhor_diferenca:
        melhor_diferenca = diferenca
        eer = (dono_barrado + impostor_aprovado) / 2

print(f"Impostores testados: {len(impostores)}")
print(f"EER do s002: {eer:.1%}")
