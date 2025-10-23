from db import engine
import pandas as pd
from sqlalchemy import text

def grab_teams(username: str) -> pd.DataFrame:
    """
    Returns all teams belonging to the given username using a subquery.
    """
    query = text("""
    SELECT *
    FROM team
    WHERE users_id = (SELECT id FROM users WHERE username=:username)
    """)
    
    with engine.connect() as conn:
        df = pd.read_sql(query, conn, params={"username": username})
    return df


def grab_team_members(team_id: int) -> pd.DataFrame:
    """
    Returns all members of a given team along with their image paths.
    """
    query = text("""
    SELECT tp.*, p.name AS pokemon_name, p.image AS pokemon_image
    FROM team_pokemon tp
    LEFT JOIN pokemon p
        ON tp.pokemon_id = p.id
    WHERE tp.team_id = :team_id
    """)
    with engine.connect() as conn:
        df = pd.read_sql(query, conn, params={"team_id": team_id})
    return df
