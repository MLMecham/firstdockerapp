#%%
import pandas as pd
import numpy as np
import re

# %%
data = pd.read_csv('pokemon_moves_dirty.csv')
data.head()
#%%
def fix_pokedex_and_name(row):
    pokedex = str(row["Pokedex"]).strip()
    name = str(row["Name"]).strip()
    
    # If Pokedex is longer than 3 characters or isn't purely numeric, assume it's form info
    if len(pokedex) > 3 or not pokedex.isdigit():
        name = f"{name} {pokedex}".strip()
        pokedex = np.nan  # or '' if you prefer empty string
    
    return pd.Series([name, pokedex])

data[["Name", "Pokedex"]] = data.apply(fix_pokedex_and_name, axis=1)


#%%
data['Pokedex'] = np.where(
    data['Level'].str.contains("#", na=False),
    data['Level'].str.split('/').str[0].str.replace('#', '', regex=False).str.lstrip('0').str.strip(),
    data['Pokedex']
)

#%%
data['Pokedex'].str.len().unique()
data[data['Pokedex'].isna()]
# %%
# remove 'Level' and leave just the number
data["Level"] = (
    data["Level"]
    .astype(str)                              # ensure strings
    .str.replace(r"(?i)level", "", regex=True) # remove 'level' (case-insensitive)
    .str.extract(r"(\d+)")[0]                  # extract digits only
    .astype(float)                             # make numeric
)
data.loc[data["Level"] > 100, "Level"] = np.nan
#%%
data['Pokedex'].str.len().unique()
data[data['Pokedex'].isna()].head(100)
#%%
current_correct = data.query("Pokedex.notna()")
data_to_fix = data.query("Pokedex.isna()")

# Split into parts
split_vals = data_to_fix["Name"].str.split(" ")

# Reassign columns
data_to_fix["Pokedex"] = split_vals.str[-1]
data_to_fix["Name"] = split_vals.str[:-1].str.join(" ")

data_to_fix['Pokedex'].value_counts(dropna=False)
current_correct['Pokedex'].value_counts(dropna=False)

data = pd.concat([current_correct, data_to_fix], ignore_index=True)
data



#%%
# I need to save this table.
# Then I need to join this table to pokemon, then join it to moves
# After that I just grab the primary keys and boom, I have my pokemon_moves_sql.csv