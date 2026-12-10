# Protótipo baseline: biometria comportamental (dinâmica de digitação)

Projeto de Iniciação Científica: *Estudo e desenvolvimento de algoritmos para mapeamento e detecção de fraudes em transações financeiras* (Fatec Cotia, Centro Paula Souza).

Esta pasta reúne um protótipo simples de **biometria comportamental**, uma das seis tecnologias estudadas no projeto. A pergunta que ele responde é: **"quem está digitando é o dono da conta?"**. Ele corresponde a um dos protótipos *baseline* previstos na Fase 3 (Estudo Comparativo) do plano de trabalho.

> Os scripts de revisão sistemática (R1) ficam em `revisao/`. Esta pasta é independente dela.

## Origem

- **Ideia original:** Samuel de Souza Ribeiro, 20/10/2026.
- **Organização e documentação:** Felipe dos Santos Vieira, dezembro/2026.
- **Orientação:** Prof. Braz Izaias da Silva Junior.

## Base de dados

Os scripts usam a **CMU Keystroke Dynamics Benchmark Data Set**, de Killourhy e Maxion (2009), a mesma base citada no R1.

- **51 pessoas** (`s002` a `s057`, com lacunas na numeração), cada uma digitando a mesma senha (`.tie5Roanl`) **400 vezes**, em 8 sessões de 50 repetições. Total: **20.400 digitações**, sem valores ausentes.
- O arquivo tem **34 colunas**:
  - `subject`: identificador da pessoa.
  - `sessionIndex`: sessão de coleta (1 a 8).
  - `rep`: repetição dentro da sessão (1 a 50).
  - **31 colunas de tempo, em segundos**, que descrevem o ritmo de digitação:
    - `H.<tecla>`: tempo que a tecla ficou pressionada (*hold*).
    - `DD.<tecla1>.<tecla2>`: intervalo entre o pressionar de uma tecla e o da seguinte (*down-down*).
    - `UD.<tecla1>.<tecla2>`: intervalo entre soltar uma tecla e pressionar a seguinte (*up-down*). Pode ser negativo quando a próxima tecla é pressionada antes de soltar a anterior.
- Os scripts usam `dados.columns[3:]`, ou seja, todas as colunas a partir da 4ª (as 31 de tempo).

**O arquivo CSV não está neste repositório** (está no `.gitignore`). O arquivo usado pelo projeto é o `DSL-StrongPasswordData.csv` da base original. Baixe-o na página da base (Carnegie Mellon University, "Keystroke Dynamics - Benchmark Data Set") e salve como:

```
prototipos/biometria_comportamental/dados/DSL-StrongPasswordData.csv
```

Referência:

> KILLOURHY, K. S.; MAXION, R. A. Comparing anomaly-detection algorithms for keystroke dynamics. In: IEEE/IFIP DSN, 2009. **Proceedings** [...]. IEEE, 2009. p. 125-134.

## Como o detector funciona

1. **Perfil do dono:** média das 200 primeiras digitações da pessoa (as 31 colunas de tempo).
2. **Pontuação:** para cada digitação nova, calcula-se a distância de Manhattan até o perfil (soma das diferenças absolutas das 31 colunas). Quanto maior a distância, mais suspeita a digitação.
3. **Decisão:** se a distância fica abaixo de um limiar, a digitação é aprovada; se fica acima, é barrada.
4. **Avaliação:** o limiar varia por todos os valores possíveis. O resultado é o **EER** (*Equal Error Rate*), ponto em que a taxa de dono barrado (falso positivo) e a de impostor aprovado (falso negativo) são iguais. Quanto menor o EER, melhor.

### Protocolo de teste

| Conjunto | Dados |
|---|---|
| Treino | 200 primeiras digitações do dono |
| Teste do dono | 200 digitações restantes do dono |
| Impostores | 5 primeiras digitações de cada uma das outras 50 pessoas (250 no total) |

## Arquivos

| Arquivo | O que faz |
|---|---|
| `01_perfil_medio.py` | Carrega a base e calcula o perfil médio do usuário `s002`. É a etapa mais básica. |
| `02_eer_um_usuario.py` | Calcula o EER do usuário `s002` contra os impostores. |
| `03_eer_todos.py` | Repete o cálculo para todas as pessoas da base e imprime o EER médio, o do usuário mais fácil e o do mais difícil. |

> Se os arquivos ainda estiverem com os nomes antigos (`meu_detector.py`, `detector_simples.py`, `detector_media.py`), renomeie-os com `git mv` para preservar o histórico.

## Como executar

Requisitos: Python 3.9 ou superior, com `numpy` e `pandas`.

```bash
pip install numpy pandas
cd prototipos/biometria_comportamental
python 03_eer_todos.py
```

Os scripts leem o arquivo em `dados/DSL-StrongPasswordData.csv`, caminho relativo à pasta onde são executados. Rode-os de dentro de `prototipos/biometria_comportamental`.

## Resultados

Execução do `03_eer_todos.py` sobre o `DSL-StrongPasswordData.csv` completo (51 pessoas, 20.400 digitações), em 5 segundos.

| Medida | Valor |
|---|---|
| Pessoas testadas | 51 |
| EER médio | **15,3%** |
| EER da pessoa mais fácil | 1,1% |
| EER da pessoa mais difícil | 48,0% |
| EER do usuário `s002` (`02_eer_um_usuario.py`) | 24,0% |

Data da execução: 10/12/2026 · Python 3.12.3, numpy 2.5.4, pandas 3.0.6

**Leitura dos resultados:**

- O EER médio de 15,3% é o valor esperado para este detector na base CMU (distância de Manhattan sem normalização). Confira com a tabela do artigo original antes de citar.
- A diferença entre 1,1% e 48,0% mostra o ponto principal: o desempenho depende muito da pessoa. Para quem tem EER perto de 48%, o detector praticamente não separa o dono do impostor.
- O `s002` (24,0%) está **pior que a média**. Ele serve para teste, mas não representa o desempenho geral do detector.

## Limitações

- É a versão mais simples do detector: distância de Manhattan sobre o perfil médio, **sem normalização** dos tempos.
- O limiar do EER é escolhido sobre as próprias pontuações de teste, como em avaliações de benchmark. Isso mede a separação entre dono e impostor, não o desempenho de um sistema com limiar fixo em produção.
- Os impostores são pontuados contra o perfil de cada dono, mas só 5 digitações de cada um entram no teste.
- A base mede **digitação de uma senha**, não transações financeiras. Os resultados servem de referência para a biometria comportamental e não são comparáveis diretamente com modelos treinados em bases de transações.
- O desempenho varia muito de pessoa para pessoa, o que o `03_eer_todos.py` mostra pela diferença entre o EER mínimo e o máximo.

## Próximos passos

- [x] Rodar os três scripts e preencher a tabela de resultados.
- [ ] Conferir o resultado com o artigo original de Killourhy e Maxion (2009).
- [ ] Testar variações do detector: normalização dos tempos, distância de Mahalanobis, mais de uma métrica.
- [ ] Definir com o orientador como esse baseline entra na comparação com as outras técnicas da Fase 3.
