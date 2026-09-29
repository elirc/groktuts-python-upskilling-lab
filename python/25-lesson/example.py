# Strategy pattern example
from typing import Protocol

class DiscountStrategy(Protocol):
    def apply(self, amount: float) -> float: ...

class NoDiscount:
    def apply(self, amount: float) -> float: return amount

class TenPercent:
    def apply(self, amount: float) -> float: return amount * 0.9

def checkout(amount: float, strategy: DiscountStrategy):
    return strategy.apply(amount)
