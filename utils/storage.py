import json
import os
from models.entities import User

DATA_FILE = os.path.join("data", "data.json")


def load_users(filepath: str = DATA_FILE) -> list[User]:
    """Load users from JSON. Returns an empty list if file is missing or corrupt."""
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            raw_data = json.load(file)
            return [User.from_dict(u) for u in raw_data]
    except (json.JSONDecodeError, OSError):
        return []


def save_users(users: list[User], filepath: str = DATA_FILE) -> None:
    """Save a list of User objects to JSON."""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump([u.to_dict() for u in users], file, indent=2)
