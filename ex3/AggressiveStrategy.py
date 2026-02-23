from typing import Dict, List
from .GameStrategy import GameStrategy
from ex0.CreatureCard import CreatureCard


class AggressiveStrategy(GameStrategy):
    def __init__(self) -> None:
        self.available_mana = 5

    def execute_turn(self, hand: List, battlefield: List) -> Dict:
        actions = {
            'cards_played': [],
            'mana_used': 0,
            'targets_attacked': battlefield,
            'damage_dealt': 0
        }
        len_hand = len(hand)
        for i in range(len_hand - 1):
            for j in range(i + 1, len_hand):
                if hand[i].cost > hand[j].cost:
                    temp = hand[i]
                    hand[i] = hand[j]
                    hand[j] = temp
                j += 1
            i += 1

        for card in hand:
            if self.available_mana < card.cost:
                break
            result = card.play({'available_mana': self.available_mana})
            self.available_mana -= card.cost
            if result:
                actions.get("cards_played").append(result.get('card_played'))
                if actions.get("mana_used") is not None:
                    actions["mana_used"] += result.get('mana_used')
                if actions.get("damage_dealt") is not None:
                    if isinstance(card, CreatureCard):
                        actions["damage_dealt"] += card.attack
                    else:
                        actions["damage_dealt"] += card.cost

        return actions

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: List) -> List:
        return available_targets
