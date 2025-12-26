class Finance:
    def __init__(self):
        self.balance = 1000
        self.daily_cost = 40

    def calculate(self, animals):
        income = animals * 25
        self.balance += income - self.daily_cost
