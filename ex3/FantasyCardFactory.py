from .CardFactory import CardFactory
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex1.Deck import Deck
from typing import Dict, Optional, Union

name_type = Optional[Union[str, int]]


class FantasyCardFactory(CardFactory):
    def create_creature(self, name_or_power: name_type = None) -> Card:
        if name_or_power.lower() == 'goblin':
            return CreatureCard('Goblin Warrior', 2, 'Common', 1, 1)
        elif name_or_power.lower() == 'dragon':
            return CreatureCard('Fire Dragon', 5, 'Legendary', 7, 5)
        else:
            return CreatureCard("Unkown", 2, "Common", 3, 4)

    def create_spell(self, name_or_power: name_type = None) -> Card:
        if name_or_power.lower() == 'fireball':
            return SpellCard('Lightning Bolt', 3, "Common", "Effect Type")
        else:
            return SpellCard('Unkown', 5, "Common", "Effect Type")

    def create_artifact(self, name_or_power: name_type = None) -> Card:
        if name_or_power.lower() == 'mana_ring':
            return ArtifactCard('Mana Ring', 4, "Common", 4, "Effect Type")
        else:
            return ArtifactCard('Unknown', 4, "Common", 4, "Effect Type")

    def create_themed_deck(self, size: int) -> Dict:
        deck = Deck()
        for _ in range(size // 3):
            deck.add_card(self.create_creature('dragon'))
            deck.add_card(self.create_creature('goblin'))
        for _ in range(size // 3):
            deck.add_card(self.create_spell('fireball'))
        for _ in range(size // 3):
            deck.add_card(self.create_artifact('mana_ring'))
        return deck.get_deck_stats()

    def get_supported_types(self) -> Dict:
        return {
            'creatures': ['dragon', 'goblin'],
            'spells': ['fireball'],
            'artifacts': ['mana_ring']
        }
