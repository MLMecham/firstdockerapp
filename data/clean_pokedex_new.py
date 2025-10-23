#%%
import pandas as pd
import re
# %%
pokemon = pd.read_csv('pokedex_new.csv')
pokemon
# %%
pokemon.query('pokedex_number == 6')
# pokemon.query('Name == "Unown"')
# %%
import re

def clean_form_names(name):
    # Remove anything before certain form keywords (except Galarian preceded by Darmanitan)
    pattern_before = r"^(?:(?!darmanitan\s)*)\b(mega|alolan|galarian|hisuian|primal|paldean|partner|black|white|ash-)\b\s*"
    name = re.sub(pattern_before, lambda m: m.group(1).capitalize() + " ", name, flags=re.IGNORECASE)

    # Remove any “ Rotom” or “ Form” that appear AFTER “Rotom …”
    name = re.sub(r"(Rotom\s+\w+)\s+Rotom\b", r"\1", name, flags=re.IGNORECASE)
    name = re.sub(r"\bForm\b", "", name, flags=re.IGNORECASE)

    return name.strip()

# Apply it to the Name column
pokemon['Name'] = pokemon['Name'].apply(clean_form_names)

# remove all before " mega ", alolan, galarian, hisuian, primal
# Change the gen for each of those
# %%
pokemon.query('Name.str.contains("partner", case=False, regex=True)')



# %%
pokemon.to_csv('ready_pokedex.csv')
# %%
