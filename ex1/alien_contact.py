from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator
from typing import Annotated, Optional
from datetime import datetime


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = 'visual'
    PHYSICAL = 'physical'
    TELEPATHIC = 'telepathic'


class AlienContact(BaseModel):
    contact_id: Annotated[str, Field(min_length=5, max_length=15)]
    timestamp: Annotated[datetime, Field(strict=True)]
    location: Annotated[str, Field(min_length=3, max_length=100)]
    contact_type: ContactType
    signal_strength: Annotated[float, Field(strict=True, ge=0.0, le=10.0)]
    duration_minutes: Annotated[int, Field(strict=True, ge=1, le=1440)]
    witness_count: Annotated[int, Field(strict=True, ge=1, le=100)]
    message_received: Annotated[
        Optional[str], Field(max_length=500, default=None)]
    is_verified: Annotated[bool, Field(default=False)]

    def __str__(self) -> str:
        return (
            f"ID: {self.contact_id}\n"
            f"Type: {self.contact_type.value}\n"
            f"Location: {self.location}\n"
            f"Signal: {self.signal_strength}/10\n"
            f"Duration: {self.duration_minutes} minutes\n"
            f"Witnesses: {self.witness_count}\n"
            f"Message: {self.message_received}\n"
        )

    @model_validator(mode='after')
    def custom_validation(self) -> object:
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC
           and self.witness_count < 3):
            raise ValueError("Telepathic contact requires "
                             "at least 3 witnesses")
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) "
                             "should include received messages")
        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")
    alien = AlienContact(
        contact_id="AC_2024_001",
        contact_type=ContactType.RADIO,
        timestamp=datetime(2025, 11, 7),
        location="Area 51, Nevada",
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="'Greetings from Zeta Reticuli'"
    )
    print(alien)
    print("======================================")
    try:
        print("Expected validation error:")
        alien = AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.TELEPATHIC,
            timestamp=datetime(2027, 11, 7),
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            message_received="'Greetings from Zeta Reticuli'"
        )
        print(alien)
    except ValidationError as e:
        for err in e.errors():
            print(err['msg'])
    except Exception as e:
        print(e)


if __name__ == '__main__':
    main()
