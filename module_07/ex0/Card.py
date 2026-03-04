from typing import Dict
from abc import ABC


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: str) -> None:
        self.name = name
        self.cost = cost
        self.rarity = rarity

    def play(self, game_state: Dict) -> Dict:
        pass

    play.__isabstractmethod__ = True

    def get_card_info(self) -> Dict:
        return {
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity
        }

    def is_playable(self, available_mana: int) -> bool:
        if available_mana >= self.cost:
            return True
        return False
