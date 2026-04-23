from .models import ParkingSpot, Ticket, Vehicle
from .pricing import PricingStrategy
from enum import Enum

class ParkingLotFullError(Exception):
    pass

class TicketNotFoundError(Exception):
    pass

class ParkingLot:
    def __init__(self, spots: list[ParkingSpot], pricing_strategy: PricingStrategy):
        self.spots = spots
        self.pricing_strategy = pricing_strategy
        self.tickets = {}
        self.ticket_counter = 0

    def park(self, vehicle: Vehicle) -> Ticket:
        for spot in sorted(self.spots, key=lambda s: s.size.value):
            if not spot.is_occupied and self._fits(spot, vehicle):
                spot.is_occupied = True
                spot.vehicle = vehicle
                self.ticket_counter += 1
                ticket = Ticket(f"T{self.ticket_counter}", vehicle, spot.spot_id, datetime.now())
                self.tickets[ticket.ticket_id] = ticket
                return ticket
        raise ParkingLotFullError("No fitting spot available.")

    def unpark(self, ticket_id: str) -> float:
        if ticket_id not in self.tickets:
            raise TicketNotFoundError("Ticket not found.")
        ticket = self.tickets.pop(ticket_id)
        spot = next(spot for spot in self.spots if spot.spot_id == ticket.spot_id)
        spot.is_occupied = False
        spot.vehicle = None
        ticket.exit_time = datetime.now()
        return self.pricing_strategy.calculate_fee(ticket)

    def available_spots_count(self, size: str | None = None) -> int:
        if size:
            return sum(1 for spot in self.spots if not spot.is_occupied and spot.size.value >= SpotSize[size].value)
        return sum(1 for spot in self.spots if not spot.is_occupied)

    def _fits(self, spot: ParkingSpot, vehicle: Vehicle) -> bool:
        if vehicle.vehicle_type == VehicleType.BIKE:
            return spot.size in {SpotSize.SMALL, SpotSize.MEDIUM, SpotSize.LARGE}
        elif vehicle.vehicle_type == VehicleType.CAR:
            return spot.size in {SpotSize.MEDIUM, SpotSize.LARGE}
        elif vehicle.vehicle_type == VehicleType.TRUCK:
            return spot.size == SpotSize.LARGE
        return False