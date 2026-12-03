RATES = {"USD": 1, "INR": 80}

class Converter:
    def __init__(self):
        self.cache = {}

    def convert(self, amount, currency):
        if amount not in self.cache:
            self.cache[amount] = amount * RATES[currency]
        return self.cache[amount]
