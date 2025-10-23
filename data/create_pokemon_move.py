#%%
import requests
import pandas as pd
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
# %%
moves = pd.read_csv('moves.csv')
# %%
moves['URL'].head()
# %%
# List of move URLs (example)
# move_urls = [
#     "https://pokemondb.net/move/absorb",
#     "https://pokemondb.net/move/tackle",
#     "https://pokemondb.net/move/thunderbolt",
#     # add more move URLs here
# ]

move_urls = moves['URL'].dropna().tolist()

#%%
# all_pokemon_moves = []

# for url in move_urls:
#     move_name = url.split('/')[-1].replace('-', ' ').title()  # get move name from URL
    
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, 'html.parser')
    
#     pokemon_divs = soup.select("div.infocard-list div.infocard")
    
#     for div in pokemon_divs:
#         name_tag = div.find("a", class_="ent-name")
#         number_tag = div.find("small")  # Pokédex number
#         small_tags = div.find_all("small", class_="text-muted")
#         level = small_tags[1].text if len(small_tags) > 1 else None  # usually the second small tag

#         if name_tag and number_tag:
#             name = name_tag.text
#             pokedex_number = (
#                 number_tag.text
#                 .split('/')[0]       # take left side of '/'
#                 .replace('#','')     # remove '#'
#                 .lstrip('0')         # remove leading zeros
#                 .strip()
#             )
#             all_pokemon_moves.append({
#                 "Move": move_name,
#                 "Name": name,
#                 "Pokedex": pokedex_number,
#                 "Level": level
#             })


#%%
# This just grabs level up, egg,
# Limit number of threads (10–20 is a good range)
MAX_WORKERS = 10

def scrape_move(url):
    """Scrape one move URL and return a list of Pokémon entries."""
    results = []
    try:
        move_name = url.split('/')[-1].replace('-', ' ').title()
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        pokemon_divs = soup.select("div.infocard-list div.infocard")

        for div in pokemon_divs:
            name_tag = div.find("a", class_="ent-name")
            number_tag = div.find("small")
            small_tags = div.find_all("small", class_="text-muted")
            level = small_tags[1].text if len(small_tags) > 1 else None

            if name_tag and number_tag:
                name = name_tag.text
                pokedex_number = (
                    number_tag.text
                    .split('/')[0]
                    .replace('#', '')
                    .lstrip('0')
                    .strip()
                )
                results.append({
                    "Move": move_name,
                    "Name": name,
                    "Pokedex": pokedex_number,
                    "Level": level
                })

    except Exception as e:
        print(f"❌ Error scraping {url}: {e}")
    return results


# %%
all_pokemon_moves = []

start = time.time()

# Run N at a time
with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
    futures = [executor.submit(scrape_move, url) for url in move_urls]

    for future in as_completed(futures):
        all_pokemon_moves.extend(future.result())

end = time.time()
print(f"Scraped {len(all_pokemon_moves)} entries in {end - start:.2f} seconds.")


#%%
# Create DataFrame
pokemon_df = pd.DataFrame(all_pokemon_moves)
pokemon_df['Pokedex'] = (
    pokemon_df['Pokedex']
    .str.split('/')   # split by '/'
    .str[0]           # take the left part
    .str.replace('#', '', regex=False)  # remove the '#'
    .str.lstrip('0')  # remove leading zeros
    .str.strip()      # remove leading/trailing spaces
)


# %%
pokemon_df
pokemon_df.query('Move == "Population Bomb"')
# pokemon_df[pokemon_df['Move'].str.contains('evoboost', case=False, regex=True)]


# pokemon_df.query('Move == "thunderbolt"')

# %%
pokemon_df.to_csv('pokemon_moves_dirty.csv')