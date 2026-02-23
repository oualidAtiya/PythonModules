from .CardFactory import CardFactory
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex1.Deck import Deck
from typing import Dict, Optional, Union
from random import randint
from enum import Enum


class Names(Enum):
    GOBLIN = 'goblin'
    DRAGON = 'dragon'
    FIREBALL = 'fireball'
    MANA_RING = 'mana_ring'


name_type = Optional[Union[str, int]]


class FantasyCardFactory(CardFactory):
    def __init__(self):
        self.types = {
            'creatures': ['dragon', 'goblin'],
            'spells': ['fireball'],
            'artifacts': ['mana_ring']
        }

    def create_creature(self, name_or_power: name_type = None) -> Card:
        name = name_or_power.lower()
        if name and name in self.types.get('creatures'):
            if name == Names.GOBLIN.value:
                return CreatureCard('Goblin Warrior', 2, 'Common', 1, 1)
            elif name == Names.DRAGON.value:
                return CreatureCard('Fire Dragon', 5, 'Legendary', 7, 5)
            else:
                return CreatureCard(name.capitalize(), 3, 'Common', 2, 1)
        else:
            raise ValueError(f"this {name_or_power} is not valid creature")

    def create_spell(self, name_or_power: name_type = None) -> Card:
        name = name_or_power.lower()
        if name and name in self.types.get('spells'):
            if name == Names.FIREBALL.value:
                return SpellCard('Lightning Bolt', 3, "Common", "Effect Type")
            else:
                return SpellCard(name.capitalize(), 4, "Common", "Effect Type")
        else:
            raise ValueError(f"this {name_or_power} is not valid spell")

    def create_artifact(self, name_or_power: name_type = None) -> Card:
        name = name_or_power.lower()
        if name and name in self.types.get('artifacts'):
            if name == Names.MANA_RING.value:
                return ArtifactCard('Mana Ring', 4, "Common", 4, "Effect Type")
            else:
                return ArtifactCard(name.capitalize(), 4, "Common", 4, "Effec")
        else:
            raise ValueError(f"this {name_or_power} is not valid artifacts")

    def create_themed_deck(self, size: int) -> Dict:
        deck = Deck()
        division = randint(3, 3)
        for _ in range(size // division):
            deck.add_card(self.create_creature('dragon'))
            deck.add_card(self.create_creature('goblin'))
        for _ in range(size // division):
            deck.add_card(self.create_spell('fireball'))
        for _ in range(size // division):
            deck.add_card(self.create_artifact('mana_ring'))
        return deck.get_deck_stats()

    def get_supported_types(self) -> Dict:
        return self.types
