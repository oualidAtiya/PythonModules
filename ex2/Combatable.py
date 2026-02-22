from abc import ABC
from typing import Dict


class Combatable(ABC):
    def attack(self, target) -> Dict:
        pass

    def defend(self, incoming_damage: int) -> Dict:
        pass

    def get_combat_stats(self) -> Dict:
        pass

    attack.__isabstractmethod__ = True
    defend.__isabstractmethod__ = True
    get_combat_stats.__isabstractmethod__ = True
