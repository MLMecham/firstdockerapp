#%%
import requests
import pandas as pd
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

# %%
import requests
import pandas as pd
from bs4 import BeautifulSoup

# URL of the page with the item table
url = "https://pokemondb.net/item/all"

# Fetch and parse
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Find all rows in the table
rows = soup.find_all("tr")

data = []

for row in rows:
    cells = row.find_all("td")
    if len(cells) >= 3:
        name_cell = cells[0]
        type_cell = cells[1]
        effect_cell = cells[2]

        name = name_cell.find("a").get_text(strip=True)
        item_type = type_cell.get_text(strip=True)
        effect = effect_cell.get_text(strip=True)

        # Only keep Hold items or Berries
        if item_type in ["Hold items", "Berries"]:
            data.append({"Name": name, "Type": item_type, "Effect": effect})

# Create DataFrame
df = pd.DataFrame(data)

# %%
clean = df.reset_index()
clean.rename(columns={'index': 'id'}, inplace=True)
clean.columns

# %%
# Save the results
clean.to_csv('items.csv', index=False)
# %%
