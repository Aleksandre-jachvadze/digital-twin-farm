from engine.animal import Animal

class Farm:
    def __init__(self):
        self.animals = []

    def add_animal(self, kind="Cow"):
        self.animals.append(Animal(kind))

    def simulate(self, weather):
        alive = []
        for animal in self.animals:
            animal.simulate_day(weather)
            if animal.health > 0:
                alive.append(animal)
        self.animals = alive
