from dataclasses import dataclass
from enum import Enum
from datetime import datetime

class VehicleType(Enum):
    CAR = "CAR"
    BIKE = "BIKE"
    TRUCK = "TRUCK"

class SpotSize(Enum):
    SMALL = "SMALL"
    MEDIUM = "MEDIUM"
    LARGE = "LARGE"

@dataclass
class Vehicle:
    license_plate: str
    vehicle_type: VehicleType

@dataclass
class ParkingSpot:
    spot_id: str
    size: SpotSize
    is_occupied: bool = False
    vehicle: Vehicle | None = None

@dataclass
class Ticket:
    ticket_id: str
    vehicle: Vehicle
    spot_id: str
    entry_time: datetime
    exit_time: datetime | None = None