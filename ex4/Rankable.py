from abc import ABC


class Rankable(ABC):
    def calculate_rating(self) -> int:
        pass

    def update_wins(self, wins: int) -> None:
        pass

    def update_losses(self, losses: int) -> None:
        pass

    def get_rank_info(self) -> dict:
        pass

    calculate_rating.__isabstractmethod__ = True
    update_wins.__isabstractmethod__ = True
    update_losses.__isabstractmethod__ = True
    get_rank_info.__isabstractmethod__ = True
