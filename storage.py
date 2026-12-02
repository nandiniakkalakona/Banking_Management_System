
import json
import os


# Load data from JSON file
def load_data(file_name):

    file_path = os.path.join("data", file_name)

    with open(file_path, "r") as file:
        data = json.load(file)

    return data


# Save data into JSON file
def save_data(file_name, data):

    file_path = os.path.join("data", file_name)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)

    print("Data saved successfully!")
