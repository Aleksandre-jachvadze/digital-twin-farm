import random

class Weather:
    def __init__(self):
        self.state = "normal"

    def next_day(self):
        self.state = random.choice(["normal", "hot", "cold", "rain"])
        return self.state
