#%%
import pandas as pd
import numpy as np
# %%
data = pd.read_csv('pokedex.csv')
data.head()
# %%
# Replace the column name "Index" with "pokedex_number"
data.columns = data.columns.str.replace("Index", "pokedex_number")

data.head()
# %%
# Create a new index starting from 1
data.index = range(1, len(data) + 1)
data.index.name = "id"

data.head()

#%%
# I need to add generation number for each pokemon
# Add new columns with default values
data['generation'] = 0
data['is_legendary'] = False
data['is_mythical'] = False

data.head()

#%%
# Assign generation based on pokedex_number
def assign_generation(row):
    num = row['pokedex_number']
    if 1 <= num <= 151:
        return 1
    elif 152 <= num <= 251:
        return 2
    elif 252 <= num <= 386:
        return 3
    elif 387 <= num <= 493:
        return 4
    elif 494 <= num <= 649:
        return 5
    elif 650 <= num <= 721:
        return 6
    elif 722 <= num <= 809:
        return 7
    elif 810 <= num <= 898:
        return 8
    elif 899 <= num <= 1025:
        return 9
    return 0

data['generation'] = data.apply(assign_generation, axis=1)

# Assign legendary and mythical using pokedex_number
legendary_ids = {144, 145, 146, 150, 151, 243, 244, 245, 249, 250, 251, 380, 381, 382, 383, 384, 385, 386,
                 487, 488, 489, 490, 491, 492, 493, 638, 639, 640, 641, 642, 643, 644, 645, 646, 647, 648, 649,
                 718, 719, 720, 721}

mythical_ids = {151, 251, 382, 483, 484, 485, 486, 487, 488, 489, 490, 491, 492, 493}  # example subset

data['is_legendary'] = data['pokedex_number'].isin(legendary_ids)
data['is_mythical'] = data['pokedex_number'].isin(mythical_ids)

# Preview the DataFrame
data.head()


# %%
data.to_csv('pokedex_new.csv')
# %%
