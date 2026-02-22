from ex0.Card import Card
from typing import Dict
from enum import Enum


class Type(Enum):
    ARTIFICATE = 'Artifact'


class ArtifactCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 durability: int, effect: str) -> None:
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect
        self.type = Type.ARTIFICATE.value

    def play(self, game_state: Dict) -> Dict:
        self.durability -= 1
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': self.effect,
        }

    def activate_ability(self) -> Dict:
        if self.durability <= 0:
            return {
                'artifact': self.name,
                'activated': False,
                'reason': 'No durability remaining',
            }
        self.durability -= 1
        return {
            'artifact': self.name,
            'activated': True,
            'effect': self.effect,
            'durability_remaining': self.durability,
        }
