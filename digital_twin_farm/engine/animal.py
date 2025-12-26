class Animal:
    def __init__(self, kind):
        self.kind = kind
        self.health = 100
        self.hunger = 0
        self.age = 0

    def simulate_day(self, weather):
        self.age += 1
        self.hunger += 10

        if weather == "hot":
            self.health -= 6
        elif weather == "cold":
            self.health -= 4

        if self.hunger > 50:
            self.health -= 10

        self.health = max(self.health, 0)
