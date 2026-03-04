from abc import ABC
from ex0.Card import Card
from typing import Dict, Optional, Union

name_type = Optional[Union[str, int]]


class CardFactory(ABC):
    def create_creature(self, name_or_power: name_type = None) -> Card:
        pass

    def create_spell(self, name_or_power: name_type = None) -> Card:
        pass

    def create_artifact(self, name_or_power: name_type = None) -> Card:
        pass

    def create_themed_deck(self, size: int) -> Dict:
        pass

    def get_supported_types(self) -> Dict:
        pass

    create_creature.__isabstractmethod__ = True
    create_spell.__isabstractmethod__ = True
    create_artifact.__isabstractmethod__ = True
    create_themed_deck.__isabstractmethod__ = True
    get_supported_types.__isabstractmethod__ = True
