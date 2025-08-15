# %%
import pandas as pd

df = pd.read_csv('../data/transacoes.csv', sep=';')
# %%
df
# %%
df.shape
# %%
df.info(memory_usage='deep')
# %%
df.dtypes
# %%
df.rename(columns={
    'QtdePontos': 'qtPontos',
    'DescSistemaOrigem': 'SistemaOrigem',
    })
# %%
df[['IdCliente', 'QtdePontos']]
# %%
