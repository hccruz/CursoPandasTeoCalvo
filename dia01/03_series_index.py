# %%
import pandas as pd

idades = [
    32, 38, 30, 30, 31,
    35, 25, 29, 31, 37,
    27, 23, 36, 33, 32
]

series_idades = pd.Series(idades)
series_idades
# %%

idades[0]
idades[-1]

# %%

series_idades[0]

# %%

series_idades = series_idades.sort_values()
series_idades
# %%
series_idades.iloc[0]
# %%
series_idades.iloc[-1]
# %%
series_idades.iloc[:3]
# %%
series_idades[::-1]
# %%

idades = [
    32, 38, 30, 30, 31,
    35, 25, 29, 31, 37,
    27, 23, 36, 33, 32
]

indexs = [
    "Teo", "Maria", "Jose", "luis", "ana",
    "Heraldo", "Renata", "Giovane", "Dani", "Nanda",
    "Naty", "Pedro", "Tito", "Roberto", "Katia"
]

series_idades = pd.Series(idades, index=indexs)
series_idades

# %%
series_idades['Teo']
# %%
