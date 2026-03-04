from enum import Enum
from typing import Annotated, List
from pydantic import BaseModel, Field, model_validator, ValidationError


class Rank(Enum):
    CADET = 'cadet'
    OFFICER = 'officer'
    LIEUTENANT = 'lieutenant'
    CAPTAIN = 'captain'
    COMMANDER = 'commander'


class CrewMember(BaseModel):
    member_id: Annotated[str, Field(min_length=3, max_length=10)]
    name: Annotated[str, Field(min_length=2, max_length=50)]
    rank:  Rank
    age: Annotated[int, Field(strict=True, ge=18, le=80)]
    specialization: Annotated[str, Field(min_length=3, max_length=30)]
    years_experience: Annotated[int, Field(strict=True, ge=0, le=50)]
    is_active: Annotated[bool, Field(default=True)]

    def __str__(self) -> str:
        return f"- {self.name} ({self.rank.value}) - {self.specialization}"


class SpaceMission(BaseModel):
    mission_id: Annotated[str, Field(min_length=5, max_length=15)]
    mission_name: Annotated[str, Field(min_length=3, max_length=100)]
    destination: Annotated[str, Field(min_length=3, max_length=50)]
    duration_days: Annotated[int, Field(strict=True, ge=1, le=3650)]
    crew: Annotated[List[CrewMember], Field(min_length=1, max_length=12)]
    mission_status: Annotated[str, Field(default="planned")]
    budget_millions: Annotated[float, Field(ge=1.0, le=10000.0)]

    @model_validator(mode='after')
    def custom_validator(self) -> object:
        if not self.mission_id.startswith('M'):
            raise ValueError('Mission ID must start with "M"')

        ranks_count = sum(
            1 for m in self.crew if m.rank in {Rank.COMMANDER, Rank.CAPTAIN})
        if ranks_count == 0:
            raise ValueError("Mission Must have at least one"
                             "Commander or Captain")

        experience_count = sum(1 for m in self.crew if m.years_experience >= 5)
        if self.duration_days > 365:
            if experience_count / len(self.crew) < 0.5:
                raise ValueError("Long missions (> 365 days) need 50%"
                                 "experienced crew (5+ years)")

        active_members = sum(1 for member in self.crew if member.is_active)
        if active_members < len(self.crew):
            raise ValueError("All crew members must be active")
        return self

    def __str__(self) -> str:
        members = "\n".join(str(member) for member in self.crew)
        return (
            f"Mission: {self.mission_name}\n"
            f"ID: {self.mission_id}\n"
            f"Destination: {self.destination}\n"
            f"Duration: {self.duration_days} days\n"
            f"Budget: ${self.budget_millions:.2f}M\n"
            f"Crew size: {len(self.crew)}\n"
            f"Crew members: \n{members}\n"
        )


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    mission = SpaceMission(
        mission_id="M12345",
        mission_name="Odyssey Explorer",
        destination="Mars",
        duration_days=300,
        budget_millions=750.5,
        crew=[
            CrewMember(
                member_id="C001",
                name="Alice Johnson",
                rank=Rank.COMMANDER,
                age=45,
                specialization="Navigation",
                years_experience=20,
                is_active=True
            ),
            CrewMember(
                member_id="C002",
                name="Bob Smith",
                rank=Rank.CAPTAIN,
                age=38,
                specialization="Engineering",
                years_experience=12,
                is_active=True
            ),
            CrewMember(
                member_id="C003",
                name="Clara Lee",
                rank=Rank.OFFICER,
                age=30,
                specialization="Medical",
                years_experience=7,
                is_active=True
            ),
            CrewMember(
                member_id="C004",
                name="David Kim",
                rank=Rank.LIEUTENANT,
                age=28,
                specialization="Science",
                years_experience=6,
                is_active=True
            )
        ]
    )
    print(mission)

    try:
        print("=========================================")
        print("Expected validation error:")
        mission = SpaceMission(
            mission_id="M12345",
            mission_name="Odyssey Explorer",
            destination="Mars",
            duration_days=300,
            budget_millions=750.5,
            crew=[
                CrewMember(
                    member_id="C003",
                    name="Clara Lee",
                    rank=Rank.OFFICER,
                    age=30,
                    specialization="Medical",
                    years_experience=7,
                    is_active=True
                ),
                CrewMember(
                    member_id="C004",
                    name="David Kim",
                    rank=Rank.LIEUTENANT,
                    age=28,
                    specialization="Science",
                    years_experience=6,
                    is_active=True
                )
            ]
        )
        print(mission)
    except ValidationError as e:
        for err in e.errors():
            print(err['msg'])
    except Exception as e:
        print(e)


if __name__ == '__main__':
    main()
