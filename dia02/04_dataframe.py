# %%
import pandas as pd

df_clientes = pd.read_csv("clientes.csv")
df_clientes
# %%
df_clientes.head()
# %%
df_clientes.tail(10)
# %%
df_clientes.sample(10)
# %%
df_clientes.shape
# %%
df_clientes.columns
# %%
df_clientes.index
# %%
df_clientes.info()
# %%
df_clientes.dtypes
# %%
