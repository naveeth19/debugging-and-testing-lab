RATES = {"USD": 1, "INR": 80}

class Converter:
    def __init__(self):
        self.cache = {}

    def convert(self, amount, currency):
        key = (amount, currency)
        if key not in self.cache:
            self.cache[key] = amount * RATES[currency]
        return self.cache[key]
