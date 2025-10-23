#%%
import pandas as pd
import numpy as np
# %%
pokemon_natures = [
    {"id": 1, "name": "Adamant", "increased_stat": "Attack", "decreased_stat": "Sp. Atk"},
    {"id": 2, "name": "Bashful", "increased_stat": None, "decreased_stat": None},
    {"id": 3, "name": "Bold", "increased_stat": "Defense", "decreased_stat": "Attack"},
    {"id": 4, "name": "Brave", "increased_stat": "Attack", "decreased_stat": "Speed"},
    {"id": 5, "name": "Calm", "increased_stat": "Sp. Def", "decreased_stat": "Attack"},
    {"id": 6, "name": "Careful", "increased_stat": "Sp. Def", "decreased_stat": "Sp. Atk"},
    {"id": 7, "name": "Docile", "increased_stat": None, "decreased_stat": None},
    {"id": 8, "name": "Gentle", "increased_stat": "Sp. Def", "decreased_stat": "Defense"},
    {"id": 9, "name": "Hardy", "increased_stat": None, "decreased_stat": None},
    {"id": 10, "name": "Hasty", "increased_stat": "Speed", "decreased_stat": "Defense"},
    {"id": 11, "name": "Impish", "increased_stat": "Defense", "decreased_stat": "Sp. Atk"},
    {"id": 12, "name": "Jolly", "increased_stat": "Speed", "decreased_stat": "Sp. Atk"},
    {"id": 13, "name": "Lax", "increased_stat": "Defense", "decreased_stat": "Sp. Def"},
    {"id": 14, "name": "Lonely", "increased_stat": "Attack", "decreased_stat": "Defense"},
    {"id": 15, "name": "Mild", "increased_stat": "Sp. Atk", "decreased_stat": "Defense"},
    {"id": 16, "name": "Modest", "increased_stat": "Sp. Atk", "decreased_stat": "Attack"},
    {"id": 17, "name": "Naive", "increased_stat": "Speed", "decreased_stat": "Sp. Def"},
    {"id": 18, "name": "Naughty", "increased_stat": "Attack", "decreased_stat": "Sp. Def"},
    {"id": 19, "name": "Quiet", "increased_stat": "Sp. Atk", "decreased_stat": "Speed"},
    {"id": 20, "name": "Quirky", "increased_stat": None, "decreased_stat": None},
    {"id": 21, "name": "Rash", "increased_stat": "Sp. Atk", "decreased_stat": "Sp. Def"},
    {"id": 22, "name": "Relaxed", "increased_stat": "Defense", "decreased_stat": "Speed"},
    {"id": 23, "name": "Sassy", "increased_stat": "Sp. Def", "decreased_stat": "Speed"},
    {"id": 24, "name": "Serious", "increased_stat": None, "decreased_stat": None},
    {"id": 25, "name": "Timid", "increased_stat": "Speed", "decreased_stat": "Attack"}
]

# %%
df = pd.DataFrame(pokemon_natures)

# Convert None to np.nan
df = df.replace({None: np.nan})

# Export CSV — empty cells = interpreted as NULL in SQLite/MySQL
df.to_csv("pokemon_natures.csv", index=False, na_rep="")
# %%
