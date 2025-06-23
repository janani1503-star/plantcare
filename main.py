from src.plant import Plant, Flower, Tree
from src.tracker import Tracker

# We will operate with a single, implicit user for simplicity
# All plants and reminders will be associated with this single user
plants = []
tracker = Tracker()

DATA_FILE = "data/app_data.json"

import json

def save_data():
    data = {
        "plants": [plant.__dict__ for plant in plants],
        "tracker_reminders": tracker.reminders
    }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
    print("Data saved.")

def load_data():
    global plants, tracker
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            plants = []
            for plant_data in data["plants"]:
                if plant_data["plant_type"].lower() == "flower":
                    plant = Flower(plant_data["name"], plant_data["care_instructions"], plant_data["color"])
                elif plant_data["plant_type"].lower() == "tree":
                    plant = Tree(plant_data["name"], plant_data["care_instructions"], plant_data["height"])
                else:
                    plant = Plant(plant_data["name"], plant_data["care_instructions"], plant_data["plant_type"])
                plants.append(plant)
            tracker.reminders = data["tracker_reminders"]
        print("Data loaded.")
    except FileNotFoundError:
        print("No saved data found.")
    except Exception as e:
        print(f"Error loading data: {e}")

def add_plant():
    name = input("Enter plant name: ")
    plant_type = input("Enter plant type (Plant, Flower, Tree): ")
    care_instructions = input("Enter care instructions: ")

    if plant_type.lower() == "flower":
        color = input("Enter flower color: ")
        plant = Flower(name, care_instructions, color)
    elif plant_type.lower() == "tree":
        height = float(input("Enter tree height (in feet): "))
        plant = Tree(name, care_instructions, height)
    else:
        plant = Plant(name, care_instructions, plant_type)

    plants.append(plant)
    print(f"{plant.name} added to your collection.")

def perform_plant_action():
    if not plants:
        print("You have no plants yet. Add some first!")
        return

    print("Your plants:")
    for i, plant in enumerate(plants):
        print(f"{i+1}. {plant.name} ({plant.plant_type})")

    try:
        plant_index = int(input("Select a plant by number: ")) - 1
        selected_plant = plants[plant_index]
    except (ValueError, IndexError):
        print("Invalid plant selection.")
        return

    action = input("Enter action (water, fertilize, bloom, grow): ")
    if action.lower() == "water":
        selected_plant.water()
    elif action.lower() == "fertilize":
        selected_plant.fertilize()
    elif action.lower() == "bloom" and isinstance(selected_plant, Flower):
        selected_plant.bloom()
    elif action.lower() == "grow" and isinstance(selected_plant, Tree):
        selected_plant.grow()
    else:
        print("Invalid action or action not applicable to this plant type.")

def track_care():
    if not plants:
        print("You have no plants yet. Add some first!")
        return

    print("Your plants:")
    for i, plant in enumerate(plants):
        print(f"{i+1}. {plant.name} ({plant.plant_type})")

    try:
        plant_index = int(input("Select a plant by number to track care: ")) - 1
        selected_plant = plants[plant_index]
    except (ValueError, IndexError):
        print("Invalid plant selection.")
        return

    care_type = input("Enter care type (e.g., watering, fertilizing, pruning): ")
    date = input("Enter date (YYYY-MM-DD): ")
    tracker.track_plant_care(selected_plant, care_type, date)

def display_reminders_cli():
    tracker.display_reminders()

def main_menu():
    while True:
        print("\n--- Plant Care Tracker Menu ---")
        print("1. Add Plant")
        print("2. Perform Plant Action")
        print("3. Track Care")
        print("4. Display Reminders")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_plant()
        elif choice == '2':
            perform_plant_action()
        elif choice == '3':
            track_care()
        elif choice == '4':
            display_reminders_cli()
        elif choice == '5':
            save_data()
            print("Exiting Plant Care Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    load_data()
    main_menu()


