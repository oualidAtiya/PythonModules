from .Combatable import Combatable
from .Magical import Magical
from ex0.Card import Card
from typing import Dict, List
from enum import Enum


class CombatType(Enum):
    MELEE = 'melee'


class EliteCard(Card, Combatable, Magical):
    def __init__(self, name: str, cost: int, rarity: str, attack: int,
                 defense: int) -> None:
        super().__init__(name, cost, rarity)
        self.att = attack
        self.defense = defense

    def play(self, game_state: Dict) -> Dict:
        is_playable = self.is_playable(game_state['available_mana'])
        print(f"Playing {self.name} with {game_state['available_mana']} "
              "mana available:")
        print("Playable:", is_playable)
        if is_playable:
            return {
                'card_played': self.name,
                'mana_used': self.cost,
                'effect': 'Elite summoned to battlefield'
            }
        return {}

    def attack(self, target) -> Dict:
        return {
            'attacker': self.name, 'target': target.name,
            'damage': self.att, 'combat_type': CombatType.MELEE.value
        }

    def defend(self, incoming_damage: int) -> Dict:
        return {
            'defender': self.name, 'damage_taken': incoming_damage,
            'damage_blocked': self.defense,
            'still_alive': True
        }

    def get_combat_stats(self) -> Dict:
        return {
            'attack': self.attack,
            'defense': self.defense
        }

    def cast_spell(self, spell_name: str, targets: List) -> Dict:
        return {
            'caster': self.name, 'spell': spell_name,
            'targets': targets, 'mana_used': 4
        }

    def channel_mana(self, amount: int) -> Dict:
        return {
            'channeled': amount, 'total_mana': self.cost + amount
        }

    def get_magic_stats(self) -> Dict:
        return {
            'attack': self.attack,
            'defense': self.defense
        }
