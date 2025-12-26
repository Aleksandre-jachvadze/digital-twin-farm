import random
from engine.farm import Farm
from engine.weather import Weather
from engine.finance import Finance

class Simulator:
    def __init__(self):
        self.day = 0
        self.farm = Farm()
        self.weather = Weather()
        self.finance = Finance()

    def run_day(self):
        self.day += 1
        weather = self.weather.next_day()
        self.farm.simulate(weather)
        self.finance.calculate(len(self.farm.animals))
        event_message = self.random_event()

        return {
            "day": self.day,
            "weather": weather,
            "animals": len(self.farm.animals),
            "balance": self.finance.balance,
            "event": event_message,
            "average_health": self.average_health()
        }

    def random_event(self):
        event = random.choice(["birth", "storm", "nothing"])
        if event == "birth":
            self.farm.add_animal("Cow")
            message = "A new cow was born!"
        elif event == "storm":
            lost = min(len(self.farm.animals), random.randint(1, 2))
            self.farm.animals = self.farm.animals[:-lost]
            message = f"A storm killed {lost} animals!"
        else:
            message = "All is calm today."
        return message

    def average_health(self):
        if not self.farm.animals:
            return 0
        return sum(a.health for a in self.farm.animals) / len(self.farm.animals)
