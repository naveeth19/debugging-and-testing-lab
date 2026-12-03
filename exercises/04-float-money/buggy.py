from decimal import Decimal

def total(prices):
    return Decimal(sum(float(p) for p in prices))
