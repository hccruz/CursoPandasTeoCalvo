# %%
import pandas as pd

df = pd.read_csv("../data/transacoes.csv", sep=";")
df.head()
# %%

pontos = [10, 1, 1, 1, 50, 100, 130, 30, 25, 50]
filtro = []

valores_50_mais = []
for i in pontos:
    if i >= 50:
        valores_50_mais.append(i)

valores_50_mais

for i in pontos:
    filtro.append(i >= 50)

filtro
# %%

brinquedo = pd.DataFrame(
    {
        "nome": ["Heraldo", "Maria", "João", "Ana", "Pedro"],
        "idade": [54, 7, 16, 28, 35],
        "uf": ["SP", "RJ", "MG", "SP", "MG"],
    }
)

brinquedo
# %%

filtro = brinquedo['idade'] >= 18
filtro
# %%

brinquedo[filtro]
# %%

brinquedo[brinquedo['idade'] >= 18]

# %%

# Valores maiors ou iguais a 50 pontos
df[df['QtdePontos'] >= 50]

# %%

# Valores maiores ou iguais a 50 pontos e menores que 100 pontos
df[(df['QtdePontos'] >= 50) & (df["QtdePontos"] < 100)]

# %%

df[(df['QtdePontos'] >= 50) * (df["QtdePontos"] < 100)]

# %%

df[(df['QtdePontos'] == 1) | (df["QtdePontos"] == 100)]

# %%

df[(df['QtdePontos'] == 1) + (df["QtdePontos"] == 100)]

# %%

# Valores maiores que 0 e menores ou iguais a 50 pontos e criados a partir de 2025-01-01
df[(df['QtdePontos'] > 0) & (df['QtdePontos'] <= 50) & (df['DtCriacao'] >= '2025-01-01')]

# %%
