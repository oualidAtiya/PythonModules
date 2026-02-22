from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from .SpellCard import SpellCard
from .ArtifactCard import ArtifactCard
import random
from typing import Dict


class Deck:
    def __init__(self) -> None:
        self.cards = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for i, card in enumerate(self.cards):
            if card.name == card_name:
                self.cards.pop(i)
                return True
        return False

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        if not self.cards:
            raise ValueError("Deck is empty")
        card = random.choice(self.cards)
        type_c = card.type
        self.remove_card(card.name)
        print(f"Drew: {card.name} ({type_c})")
        return card

    def get_deck_stats(self) -> Dict:
        if not self.cards:
            return {
                'total_cards': 0, 'creatures': 0,
                'spells': 0, 'artifacts': 0, 'avg_cost': '0.00',
            }
        costs = [card.cost for card in self.cards]
        return {
            'total_cards': len(self.cards),
            'creatures': len([
                c for c in self.cards if isinstance(c, CreatureCard)]),
            'spells': len([
                c for c in self.cards if isinstance(c, SpellCard)]),
            'artifacts': len([
                c for c in self.cards if isinstance(c, ArtifactCard)]),
            'avg_cost': f"{(sum(costs) / len(costs)):.2f}"
        }
