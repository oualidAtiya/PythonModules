from ex0.Card import Card
from ex2.Combatable import Combatable
from .Rankable import Rankable
from typing import Dict
from enum import Enum


class CombatType(Enum):
    MELEE = 'melee'


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name, cost, rarity, id, rating, attack, defense):
        super().__init__(name, cost, rarity)
        self.id = id
        self.rating = rating
        self.win_record = 0
        self.lose_record = 0
        self.att = attack
        self.defense = defense

    def play(self, game_state: Dict) -> Dict:
        is_playable = self.is_playable(game_state['available_mana'])
        if is_playable:
            return {
                'card_played': self.name,
                'mana_used': self.cost,
                'effect': 'Creature summoned to battlefield'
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

    def calculate_rating(self) -> int:
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.win_record += wins

    def update_losses(self, losses: int) -> None:
        self.lose_record += losses

    def get_rank_info(self) -> Dict:
        return {
            'name': self.name,
            'rating': self.rating,
            'win_record': self.win_record,
            'lose_record': self.lose_record
        }

    def get_tournament_stats(self) -> Dict:
        return {'name': self.name, 'rating': self.rating,
                'wins': self.win_record, 'losses': self.lose_record}

    def get_combat_stats(self) -> Dict:
        return {'name': self.name, 'cost': self.cost}
