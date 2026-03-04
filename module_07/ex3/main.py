from .FantasyCardFactory import FantasyCardFactory
from .AggressiveStrategy import AggressiveStrategy
from .GameEngine import GameEngine


print("\n=== DataDeck Game Engine ===\n")
print("Configuring Fantasy Card Game...")
fantasy_factory = FantasyCardFactory()
strategy = AggressiveStrategy()
game_engine = GameEngine()
game_engine.configure_engine(fantasy_factory, strategy)
print("Factory:", game_engine.factory.__class__.__name__)
print("Strategy:", strategy.get_strategy_name())
print("Available types:", fantasy_factory.get_supported_types())
print("\nSimulating aggressive turn...")
print("Hand:", [f"{card.name} ({card.cost})" for card in game_engine.hand])
print("\nTurn execution:")
print('Strategy:', game_engine.strategy.get_strategy_name())
print("Actions:", game_engine.simulate_turn())
print("\nGame Report:", game_engine.get_engine_status())
print("\nAbstract Factory + Strategy Pattern: Maximum flexibility achieved!")
