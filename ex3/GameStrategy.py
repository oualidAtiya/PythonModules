from abc import ABC
from typing import Dict, List


class GameStrategy(ABC):
    def execute_turn(self, hand: List, battlefield: List) -> Dict:
        pass

    def get_strategy_name(self) -> str:
        pass

    def prioritize_targets(self, available_targets: List) -> List:
        pass

    execute_turn.__isabstractmethod__ = True
    get_strategy_name.__isabstractmethod__ = True
    prioritize_targets.__isabstractmethod__ = True
