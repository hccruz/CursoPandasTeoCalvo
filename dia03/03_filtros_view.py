# %%

import pandas as pd

clientes = pd.read_csv('../data/clientes.csv', sep=';')
clientes.head()
# %%

clientes[clientes['QtdePontos'] == 0]

# %%

clientes_zero = clientes[clientes['QtdePontos'] == 0].copy()
clientes_zero.head()

# %%

clientes_zero['flag_1'] = 1

# %%

clientes_zero
# %%

clientes
# %%
