
class Tracker:
    def __init__(self):
        self.reminders = {}

    def track_plant_care(self, plant, care_type, date):
        if plant.name not in self.reminders:
            self.reminders[plant.name] = []
        self.reminders[plant.name].append({'care_type': care_type, 'date': date})
        print(f"Tracking {care_type} for {plant.name} on {date}.")

    def display_reminders(self, plant_name=None):
        if plant_name:
            if plant_name in self.reminders:
                print(f"Reminders for {plant_name}:")
                for reminder in self.reminders[plant_name]:
                    print(f"  - {reminder['care_type']} on {reminder['date']}")
            else:
                print(f"No reminders for {plant_name}.")
        else:
            print("All reminders:")
            if not self.reminders:
                print("  No reminders set.")
            for plant, reminders in self.reminders.items():
                print(f"  {plant}:")
                for reminder in reminders:
                    print(f"    - {reminder['care_type']} on {reminder['date']}")


