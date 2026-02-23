from .CardFactory import CardFactory
from .GameStrategy import GameStrategy
from typing import Dict


class GameEngine:
    def __init__(self):
        self.strategy = None
        self.factory = None
        self.turns_simulated = 0
        self.total_damage = 0
        self.hand = []

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy
        self.hand.append(factory.create_creature('dragon'))
        self.hand.append(factory.create_creature('goblin'))
        self.hand.append(factory.create_spell('fireball'))

    def simulate_turn(self) -> Dict:
        self.turns_simulated += 1
        result = self.strategy.execute_turn(self.hand, ['Enemy Player'])
        self.total_damage = result.get('damage_dealt')
        return result

    def get_engine_status(self) -> Dict:
        return {
           'turns_simulated': self.turns_simulated,
           'strategy_used': self.strategy.get_strategy_name(),
           'total_damage': self.total_damage,
           'cards_created': len(self.hand)
        }
