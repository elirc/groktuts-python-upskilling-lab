from abc import ABC, abstractmethod
from typing import Protocol

class PaymentProcessor(Protocol):
    def process(self, amount: float) -> str: ...

class StripeProcessor:
    def process(self, amount: float) -> str:
        return f"Charged ${amount} via Stripe"

class PayPalProcessor:
    def process(self, amount: float) -> str:
        return f"Charged ${amount} via PayPal"

def checkout(processor: PaymentProcessor, amount: float):
    return processor.process(amount)

print(checkout(StripeProcessor(), 49.99))
