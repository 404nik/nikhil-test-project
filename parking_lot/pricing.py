from abc import ABC, abstractmethod
from .models import Ticket

class PricingStrategy(ABC):
    @abstractmethod
    def calculate_fee(self, ticket: Ticket) -> float:
        pass

class HourlyPricing(PricingStrategy):
    rates = {
        'BIKE': 1,
        'CAR': 2,
        'TRUCK': 5
    }

    def calculate_fee(self, ticket: Ticket) -> float:
        duration = (ticket.exit_time - ticket.entry_time).total_seconds() / 3600
        hours = int(duration) + (1 if duration % 1 > 0 else 0)
        return hours * self.rates[ticket.vehicle.vehicle_type.name]