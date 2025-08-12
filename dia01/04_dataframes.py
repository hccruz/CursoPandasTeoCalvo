# %%

import pandas as pd

idades = [
    32, 38, 30, 30, 31,
    35, 25, 29, 31, 37,
    27, 23, 36, 33, 32
]

nomes = [
    "Teo", "Maria", "Jose", "luis", "ana",
    "Heraldo", "Renata", "Giovane", "Dani", "Nanda",
    "Naty", "Pedro", "Tito", "Roberto", "Katia"
]

series_idades = pd.Series(idades)
series_nomes = pd.Series(nomes)
series_idades
series_nomes

# %%

df = pd.DataFrame()
df['idades'] = series_idades
df['nomes'] = series_nomes
df
# %%
type(df)
# %%
df['nomes']
# %%
df['idades']
# %%
df.iloc[0]
# %%
