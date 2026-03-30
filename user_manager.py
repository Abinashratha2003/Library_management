import json
import os

USER_FILE = "data/users.json"

def load_users():
    if not os.path.exists(USER_FILE):
        return []
    with open(USER_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)

def register_user(name):
    users = load_users()
    user = {
        "id": len(users) + 1,
        "name": name
    }
    users.append(user)
    save_users(users)
    print(f"✅ User registered! Your ID is {user['id']}")