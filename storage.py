import json
import os

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []



def save_expenses(expenses):
    temp_file = FILE_NAME + ".tmp"
    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)
    os.replace(temp_file, FILE_NAME)
