
import json
import os


class Storage:

    FILE_PATH = "data/database.json"

    @classmethod
    def save_data(cls, data):
        os.makedirs("data", exist_ok=True)

        try:
            with open(cls.FILE_PATH, "w") as file:
                json.dump(data, file, indent=4)

            print("Data saved successfully!")

        except (OSError, TypeError) as error:
            print(f"Error saving data: {error}")

    @classmethod
    def load_data(cls):
        try:
            with open(cls.FILE_PATH, "r") as file:
                return json.load(file)

        except FileNotFoundError:
            return {"users": [], "projects": [], "tasks": []}

        except json.JSONDecodeError:
            print("Warning: Database file contains invalid JSON.")
            return {"users": [], "projects": [], "tasks": []}

        except OSError as error:
            print(f"Error loading data: {error}")
            return {"users": [], "projects": [], "tasks": []}
