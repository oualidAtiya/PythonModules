from ex0.Card import Card
from enum import Enum
from typing import Dict, List


class Type(Enum):
    SPELL = 'Spell'


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type
        self.type = Type.SPELL.value

    def play(self, game_state: Dict) -> Dict:
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': self.effect_type,
        }

    def resolve_effect(self, targets: List) -> Dict:
        return {
            'spell': self.name,
            'effect_type': self.effect_type,
            'targets': targets,
            'resolved': True,
        }
