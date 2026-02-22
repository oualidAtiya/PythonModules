from .Card import Card
from typing import Dict
from enum import Enum


class Type(Enum):
    CREATURE = 'Creature'


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        self.attack = attack
        self.health = health
        self.type = Type.CREATURE.value

    def play(self, game_state: Dict) -> Dict:
        is_playable = self.is_playable(game_state['available_mana'])
        print(f"Playing {self.name} with {game_state['available_mana']} "
              "mana available:")
        print("Playable:", is_playable)
        if is_playable:
            return {
                'card_played': self.name,
                'mana_used': self.cost,
                'effect': 'Creature summoned to battlefield'
            }
        return {}

    def get_card_info(self) -> Dict:
        info = super().get_card_info()
        info.update({'attack': self.attack})
        info.update({'health': self.health})
        info.update({'type': self.type})
        return info

    def attack_target(self, target: Card) -> Dict:
        print(f"\n{self.name} attacks {target.name}:")
        target.health -= self.attack
        if target.health < 0:
            target.health = 0
        return {
            'attacker': self.name,
            'target': target.name,
            'damage_dealt': self.attack,
            'combat_resolved': True
        }
