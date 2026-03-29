import pandas as pd

USERS_PATH = "app/data/sample_data/users.csv"
ITEMS_PATH = "app/data/sample_data/items.csv"
INTERACTIONS_PATH = "app/data/sample_data/interactions.csv"

def load_users():
    return pd.read_csv(USERS_PATH)

def load_items():
    return pd.read_csv(ITEMS_PATH)

def load_interactions():
    return pd.read_csv(INTERACTIONS_PATH)