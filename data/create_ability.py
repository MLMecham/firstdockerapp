#%%
import pandas as pd
# %%
df = pd.read_csv('zgigashee_data.csv')
df
# %%
df['Special Event Ability'].value_counts()
df.columns
# %%
ability1 = df[['Primary Ability', 'Primary Ability Description']]
ability2 = df[['Secondary Ability', 'Secondary Ability Description']]
hidden = df[['Hidden Ability', 'Hidden Ability Description']]
event = df[['Special Event Ability', 'Special Event Ability Description']]

# %%
ability1.columns = ["ability", "description"]
ability2.columns = ["ability", "description"]
hidden.columns = ["ability", "description"]
event.columns = ["ability", "description"]
# %%
# Remove duplicates from each
ability1 = ability1.drop_duplicates()
ability2 = ability2.drop_duplicates()
hidden   = hidden.drop_duplicates()
event    = event.drop_duplicates()

# Concatenate all together
all_abilities = pd.concat([ability1, ability2, hidden, event], ignore_index=True)

# Drop duplicates again in case the same ability appeared in multiple places
all_abilities = all_abilities.drop_duplicates().reset_index(drop=True)

#%%
all_abilities = all_abilities.applymap(
    lambda x: x.strip('"') if isinstance(x, str) else x
)

all_abilities

# %%
all_abilities.to_csv('ready_abilites.csv')
# %%
