
class Plant:
    def __init__(self, name, plant_type, care_instructions):
        self.name = name
        self.plant_type = plant_type
        self.care_instructions = care_instructions

    def water(self):
        print(f"Watering {self.name}.")

    def fertilize(self):
        print(f"Fertilizing {self.name}.")




class Flower(Plant):
    def __init__(self, name, care_instructions, color):
        super().__init__(name, "Flower", care_instructions)
        self.color = color

    def bloom(self):
        print(f"The {self.color} {self.name} is blooming beautifully!")

class Tree(Plant):
    def __init__(self, name, care_instructions, height):
        super().__init__(name, "Tree", care_instructions)
        self.height = height

    def grow(self):
        print(f"The {self.name} (a tree) is growing taller, now {self.height} feet.")


