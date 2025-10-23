#%%
import requests
import pandas as pd
from bs4 import BeautifulSoup

# URL of the Pokémon moves page
url = "https://pokemondb.net/move/all"

#%%
# Fetch the page
# response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")

# Find the table body
table = soup.find("table", {"id": "moves"})
tbody = table.find("tbody")
rows = tbody.find_all("tr")

# Prepare lists to store data
names = []
urls = []
types = []
categories = []
powers = []
accuracies = []
pps = []
effects = []
probs = []

base_url = "https://pokemondb.net"

for row in rows:
    cells = row.find_all("td")
    
    # Name and URL
    a_tag = cells[0].find("a", class_="ent-name")
    name = a_tag.get_text(strip=True)
    url_suffix = a_tag['href']
    move_url = base_url + url_suffix
    names.append(name)
    urls.append(move_url)
    
    # Type
    type_ = cells[1].get_text(strip=True)
    types.append(type_)
    
    # Category
    category = cells[2].get("data-sort-value", "")
    categories.append(category)
    
    # Power
    power = cells[3].get_text(strip=True)
    power = None if power in ("—", "∞") else int(power)
    powers.append(power)
    
    # Accuracy (safe)
    try:
        acc = cells[4].get_text(strip=True)
        if acc in ("—", "∞"):
            acc_value = None
        else:
            acc_value = int(acc)
    except IndexError:
        acc_value = None
    accuracies.append(acc_value)
    
    # PP
    pp = cells[5].get_text(strip=True)
    pp = None if pp in ("—", "∞") else int(pp)
    pps.append(pp)
    
    # Effect
    effect = cells[6].get_text(strip=True)
    effects.append(effect)
    
    # Probability (%) (safe)
    try:
        prob = cells[7].get_text(strip=True)
        if prob in ("—", "∞"):
            prob_value = None
        else:
            prob_value = int(prob)
    except IndexError:
        prob_value = None
    probs.append(prob_value)


#%%
# Create a DataFrame
df = pd.DataFrame({
    "Name": names,
    "URL": urls,
    "Type": types,
    "Category": categories,
    "Power": powers,
    "Accuracy": accuracies,
    "PP": pps,
    "Effect": effects,
    "Prob (%)": probs
})


#%%
# Preview
df.head()

# Optional: save to CSV
df.to_csv("pokemon_moves.csv", index=False)

# %%
# Fixing the effects and description things to include what they need
# Include crit chance, the actual effect, 

fix_df = pd.read_csv('moves.csv')
condition = (
    fix_df["Description"].str.contains("type z-move", case=False, na=False)
    & ~fix_df["Description"].str.contains("exclusive", case=False, na=False)
)
fix_df.loc[condition, "Category"] = "z-move"


gmax_condition = fix_df["Description"].str.contains("G-Max", case=False, na=False)
fix_df.loc[gmax_condition, "Category"] = "g-max"

dynamax_condition = fix_df["Description"].str.contains("type dynamax", case=False, na=False)
fix_df.loc[dynamax_condition, "Category"] = "dynamax"

fix_df.loc[fix_df["Name"] == "Max Guard", "Category"] = "dynamax"


fix_df['Category'].value_counts(dropna=False)
fix_df

# fix_df[fix_df["Description"].str.contains("type dynamax", case=False, na=False)]
#%%
standard_crit = round(1/24, 4)

# Add new columns
fix_df["Crit_Chance"] = standard_crit


fix_df


always_crit_moves = [
    "Flower Trick",
    "Frost Breath",
    "Storm Throw",
    "Surging Strikes",
    "Wicked Blow",
    "Zippy Zap"
]

fix_df.loc[fix_df["Name"].isin(always_crit_moves), "Crit_Chance"] = 1.0

# List of moves with increased critical hit ratio
high_crit_moves = [
    "Air Cutter", "Aqua Cutter", "Attack Order", "Blaze Kick", "Crabhammer",
    "Cross Chop", "Cross Poison", "Drill Run",
    "Ivy Cudgel", "Leaf Blade", "Night Slash", "Poison Tail", "Psycho Cut",
    "Razor Leaf", "Shadow Claw", "Sky Attack", "Slash", "Snipe Shot",
    "Spacial Rend", "Stone Edge"
]

# Update Crit_Chance for high crit moves
fix_df.loc[fix_df["Name"].isin(high_crit_moves), "Crit_Chance"] = round(1/8, 4)

fix_df["Crit_Chance"].value_counts(dropna=False)


#%%
fix_df["Priority"] = 0
fix_df

# Priority mapping
priority_dict = {
    5: ["Helping Hand"],
    4: ["Baneful Bunker", "Burning Bulwark", "Detect", "Endure", "King's Shield", "Obstruct", "Protect", "Spiky Shield", "Silk Trap"],
    3: ["Fake Out", "Quick Guard", "Upper Hand", "Wide Guard"],
    2: ["Ally Switch", "Extreme Speed", "Feint", "First Impression", "Follow Me", "Rage Powder"],
    1: ["Accelerock", "Aqua Jet", "Baby-Doll Eyes", "Bullet Punch", "Grassy Glide", "Ice Shard", "Jet Punch",
        "Mach Punch", "Quick Attack", "Shadow Sneak", "Sucker Punch", "Thunderclap", "Vacuum Wave", "Water Shuriken"],
   -3: ["Beak Blast", "Focus Punch", "Shell Trap"],
   -4: ["Avalanche"],
   -5: ["Counter", "Mirror Coat"],
   -6: ["Circle Throw", "Dragon Tail", "Roar", "Whirlwind", "Teleport"],
   -7: ["Trick Room"]
}

# Apply the priorities
for prio, moves in priority_dict.items():
    fix_df.loc[fix_df["Name"].isin(moves), "Priority"] = prio

fix_df["Priority"].value_counts(dropna=False)

#%%
#%%
# I can do this later, its not as important
import numpy as np
fix_df["Effect"] = np.nan  # empty string as placeholder
fix_df.query("`Prob (%)`.notnull()")


# %%
fix_df.columns
fix_df = fix_df[['Name', 'Type', 'Category', 'Power', 'Accuracy', 'PP',
       'Description', 'Effect', 'Prob (%)', 'Priority', 'Crit_Chance', 'URL']]
fix_df
# %%
fix_df.to_csv('ready_moves.csv')