import pytest
from parking_lot.models import Vehicle, VehicleType, ParkingSpot, SpotSize, Ticket
from parking_lot.pricing import HourlyPricing
from parking_lot.lot import ParkingLot, ParkingLotFullError, TicketNotFoundError
from datetime import datetime, timedelta

@pytest.fixture
def parking_lot():
    spots = [
        ParkingSpot("1", SpotSize.SMALL),
        ParkingSpot("2", SpotSize.MEDIUM),
        ParkingSpot("3", SpotSize.LARGE)
    ]
    pricing_strategy = HourlyPricing()
    return ParkingLot(spots, pricing_strategy)

def test_park_car(parking_lot):
    vehicle = Vehicle("ABC123", VehicleType.CAR)
    ticket = parking_lot.park(vehicle)
    assert ticket.vehicle == vehicle
    assert ticket.spot_id == "2"

def test_park_truck_full(parking_lot):
    vehicle = Vehicle("TRK123", VehicleType.TRUCK)
    parking_lot.park(Vehicle("ABC123", VehicleType.CAR))
    parking_lot.park(Vehicle("XYZ789", VehicleType.BIKE))
    with pytest.raises(ParkingLotFullError):
        parking_lot.park(vehicle)

def test_unpark_fee(parking_lot):
    vehicle = Vehicle("ABC123", VehicleType.CAR)
    ticket = parking_lot.park(vehicle)
    ticket.exit_time = datetime.now() + timedelta(hours=1, minutes=30)
    fee = parking_lot.unpark(ticket.ticket_id)
    assert fee == 4.0  # 2 hours for CAR

def test_unpark_unknown_ticket(parking_lot):
    with pytest.raises(TicketNotFoundError):
        parking_lot.unpark("UNKNOWN")

def test_park_bike_smallest_spot(parking_lot):
    vehicle = Vehicle("BIKE123", VehicleType.BIKE)
    ticket = parking_lot.park(vehicle)
    assert ticket.spot_id == "1"  # SMALL spot