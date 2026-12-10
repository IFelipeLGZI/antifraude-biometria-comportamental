# Detector por média (ideia do Samuel, 20/10/2026)
# Base: CMU Keystroke Dynamics Benchmark (Killourhy e Maxion, 2009)
#
# Ideia: o perfil do dono é a média das digitações dele. Uma digitação nova é
# comparada com esse perfil; se a distância for pequena, aprova; se for grande, rua.

import numpy as np
import pandas as pd

dados = pd.read_csv("dados/DSL-StrongPasswordData.csv")
colunas_tempo = dados.columns[3:]   # as 31 colunas de tempo (H, DD, UD)
pessoas = dados["subject"].unique()


def distancia(digitacao, perfil):
    # Soma de quanto cada uma das 31 colunas foge da média (distância de Manhattan)
    return np.abs(digitacao - perfil).sum(axis=1)


def taxa_erro_igual(dist_dono, dist_impostor):
    # Testa vários "tantos por cento" (limiares) e acha aquele em que
    # dono barrado e impostor aprovado acontecem na mesma proporção
    melhor = None
    for limiar in np.sort(np.concatenate([dist_dono, dist_impostor])):
        dono_barrado = np.mean(dist_dono > limiar)
        impostor_aprovado = np.mean(dist_impostor <= limiar)
        diferenca = abs(dono_barrado - impostor_aprovado)
        if melhor is None or diferenca < melhor[0]:
            melhor = (diferenca, (dono_barrado + impostor_aprovado) / 2)
    return melhor[1]


erros = []
for dono in pessoas:
    do_dono = dados[dados["subject"] == dono][colunas_tempo].values
    treino, teste_dono = do_dono[:200], do_dono[200:]   # 200 pra aprender, 200 pra testar

    # Impostores: as 5 primeiras digitações de cada uma das outras 50 pessoas
    impostores = np.vstack([
        dados[dados["subject"] == outro][colunas_tempo].values[:5]
        for outro in pessoas if outro != dono
    ])

    perfil = treino.mean(axis=0)   # a média: o "jeito de digitar" do dono
    erros.append(taxa_erro_igual(distancia(teste_dono, perfil),
                                 distancia(impostores, perfil)))

erros = np.array(erros)
print(f"Pessoas testadas: {len(erros)}")
print(f"Erro médio (EER): {erros.mean():.1%}")
print(f"Pessoa mais fácil: {erros.min():.1%}   mais difícil: {erros.max():.1%}")
