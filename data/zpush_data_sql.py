#%%
import mysql.connector
import pandas as pd

#%%
# Connection settings
conn = mysql.connector.connect(
    host="localhost",          # usually localhost
    user="root",      # your MySQL user
    password="MLMecham123",  # your MySQL password
    database="pokemon"         # the schema you want to load into
)
cursor = conn.cursor()


#%%
def load_csv_to_table(file_path, table_name, column_mapping):
    """
    column_mapping: dict mapping CSV column names -> SQL column names
    e.g. {"Name": "name", "Effect": "description"}
    """
    df = pd.read_csv(file_path)

    # Optional: clean quotes in string columns
    for col in column_mapping.keys():
        if df[col].dtype == object:
            df[col] = df[col].str.strip('"')

    # Wipe existing table
    cursor.execute(f"DELETE FROM {table_name};")
    conn.commit()

    # Insert rows
    sql_columns = list(column_mapping.values())
    for _, row in df.iterrows():
        values = [None if pd.isna(row[csv_col]) else row[csv_col] for csv_col in column_mapping.keys()]
        placeholders = ", ".join(["%s"] * len(sql_columns))
        cursor.execute(
            f"INSERT INTO {table_name} ({', '.join(sql_columns)}) VALUES ({placeholders})",
            values
        )
    conn.commit()
    print(f"{table_name} loaded with {len(df)} rows.")
#%%

# load_csv_to_table(
#     r"C:/Users/mecha/OneDrive/Documents/Learning to program/byui_fall_2025/firstdockerapp/data/ready_items.csv",
#     "item",
#     {
#         "id": "id",
#         "Name": "name",
#         "Effect": "description"
#     }
# )
#%%
# # C:\Users\mecha\OneDrive\Documents\Learning to program\byui_fall_2025\firstdockerapp\data\ready_abilites.csv
# load_csv_to_table(
#     r"C:/Users/mecha/OneDrive/Documents/Learning to program/byui_fall_2025/firstdockerapp/data/ready_abilites.csv",
#     "ability",
#     {
#         "id": "id",            # CSV id → SQL id
#         "ability": "name",     # CSV ability → SQL name
#         "description": "description"  # CSV description → SQL description
#     }
# )

#%%

# load_csv_to_table(
#     r"C:/Users/mecha/OneDrive/Documents/Learning to program/byui_fall_2025/firstdockerapp/data/ready_moves.csv",
#     "move",
#     {
#         # "id": "id",                 # CSV id → SQL id
#         "Name": "name",             # CSV Name → SQL name
#         "Type": "type",             # CSV Type → SQL type
#         "Category": "category",     # CSV Category → SQL category
#         "Power": "base_power",      # CSV Power → SQL base_power
#         "Accuracy": "accuracy",     # CSV Accuracy → SQL accuracy
#         "PP": "base_pp",            # CSV PP → SQL base_pp
#         "Description": "description", # CSV Description → SQL description
#         "Effect": "effect",         # CSV Effect → SQL effect
#         "Prob (%)": "effect_chance",# CSV Prob (%) → SQL effect_chance
#         "Priority": "priority",     # CSV Priority → SQL priority
#         "Crit_Chance": "crit_chance", # CSV Crit_Chance → SQL crit_chance
#         "URL": "url"                # CSV URL → SQL url
#     }
# )

#%%

# load_csv_to_table(
#     r"C:/Users/mecha/OneDrive/Documents/Learning to program/byui_fall_2025/firstdockerapp/data/ready_pokedex.csv",
#     "pokemon",
#     {
#         # "id": "id",
#         "Image": "image",
#         "pokedex_number": "pokedex_number",
#         "Name": "name",
#         "Type 1": "type1",
#         "Type 2": "type2",
#         "Total": "base_total",
#         "HP": "base_hp",
#         "Attack": "base_attack",
#         "Defense": "base_defense",
#         "SP. Atk.": "base_special_attack",
#         "SP. Def": "base_special_defense",
#         "Speed": "base_speed",
#         "generation": "generation",
#         "is_legendary": "is_legendary",
#         "is_mythical": "is_mythical"
#     }
# )
# %%
# load_csv_to_table(
#     r"C:/Users/mecha/OneDrive/Documents/Learning to program/byui_fall_2025/firstdockerapp/data/ready_pokemon_natures.csv",
#     "nature",
#     {
#         "id": "id",
#         "name": "name",
#         "increased_stat": "increased_stat",
#         "decreased_stat": "decreased_stat"
#     }
# )
# %%
