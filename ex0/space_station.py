from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Annotated, Optional


level_type = Annotated[float, Field(strict=True, ge=0.0, le=100.0)]


class SpaceStation(BaseModel):
    station_id: Annotated[str, Field(min_length=3, max_length=10)]
    name: Annotated[str, Field(min_length=1, max_length=50)]
    crew_size: Annotated[int, Field(strict=True, ge=1, le=20)]
    power_level: level_type
    oxygen_level: level_type
    last_maintenance: Annotated[datetime, Field(strict=True)]
    is_operational: Annotated[bool, Field(default=True)]
    notes: Annotated[
        Optional[str],
        Field(max_length=200, default=None)
    ]

    def __str__(self) -> str:
        return (
            f"ID: {self.station_id}\n"
            f"Name: {self.name}\n"
            f"Crew: {self.crew_size} people\n"
            f"Power: {self.power_level}%\n"
            f"Oxygen: {self.oxygen_level}%\n"
            f"Status: {self.is_operational}\n"
        )


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    try:
        print("Valid station created:")
        space = SpaceStation(
            station_id="ISS001", name="International Space Station",
            crew_size=6, power_level=85.5, oxygen_level=92.3,
            last_maintenance=datetime(2026, 3, 3, 15, 30, 45)
        )
        print(space)
    except ValidationError as e:
        for err in e.errors():
            print(err['msg'])
    except Exception as e:
        print(e)
    print("========================================")
    try:
        print("Expected validation error:")
        space = SpaceStation(
            station_id="ISS002", name="International Space Station",
            crew_size=21, power_level=65.5, oxygen_level=32.3,
            last_maintenance=datetime(2025, 3, 3, 15, 30, 45)
        )
        print(space)
    except ValidationError as e:
        for err in e.errors():
            print(err['msg'])
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
