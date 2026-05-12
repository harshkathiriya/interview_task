import json


def load_employees():
    try:
        with open("employees.json", "r") as file:
            employees = json.load(file)
            return employees

    except FileNotFoundError:
        print("Error: employees.json file not found.")
        return []

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")
        return []