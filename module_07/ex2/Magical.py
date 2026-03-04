from abc import ABC
from typing import Dict, List


class Magical(ABC):
    def cast_spell(self, spell_name: str, targets: List) -> Dict:
        pass

    def channel_mana(self, amount: int) -> Dict:
        pass

    def get_magic_stats(self) -> Dict:
        pass

    cast_spell.__isabstractmethod__ = True
    channel_mana.__isabstractmethod__ = True
    get_magic_stats.__isabstractmethod__ = True
