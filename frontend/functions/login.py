# login.py
from db import engine
from sqlalchemy import text

def check_login(username: str, password: str) -> bool:
    """
    Check if the provided username and password match a user in the database.
    
    Args:
        username (str): The username to check
        password (str): The password to check
    
    Returns:
        bool: True if the username/password match, False otherwise
    """
    query = text("SELECT 1 FROM users WHERE username=:username AND password=:password")
    
    with engine.connect() as conn:
        result = conn.execute(query, {"username": username, "password": password}).fetchone()
        return result is not None
    
# functions/login.py
def username_exists(username: str) -> bool:
    """
    Returns True if the username already exists in the database.
    """
    query = text("SELECT 1 FROM users WHERE username=:username")
    with engine.connect() as conn:
        result = conn.execute(query, {"username": username}).fetchone()
        return result is not None

    
def create_user(username: str, password: str, email: str) -> bool:
    """
    Create a new user if the username does not exist.
    
    Returns True if the user was created, False if the username already exists.
    """
    if username_exists(username):
        return False  # user already exists
    
    query = text("""
    INSERT INTO users (username, password, email)
    VALUES (:username, :password, :email)
    """)
    with engine.connect() as conn:
        conn.execute(query, {"username": username, "password": password, "email": email})
        conn.commit()
    return True