from .TournamentCard import TournamentCard


class TournamentPlatform:
    def __init__(self):
        self.cards = []
        self.rating_list = []
        self.matches_played = 0

    def register_card(self, card: TournamentCard) -> str:
        if isinstance(card, TournamentCard):
            self.rating_list.append(card.rating)
            self.cards.append(card)
            return f"\n{card.name} (ID: {card.id}):"

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        self.matches_played += 1
        c1 = next(card for card in self.cards if card.id == card1_id)
        c2 = next(card for card in self.cards if card.id == card2_id)
        winner = c1 if c1.rating > c2.rating else c2
        loser = c1 if c1.rating < c2.rating else c2
        winner.update_wins(1)
        loser.update_losses(1)
        winner.rating += 16
        loser.rating -= 16
        return {
            'winner': winner.id,
            'loser': loser.id,
            'winner_rating': winner.rating,
            'loser_rating': loser.rating
        }

    def get_leaderboard(self) -> list:
        cards_count = len(self.cards)
        for i in range(cards_count - 1):
            for j in range(i + 1, cards_count):
                if self.cards[i].rating < self.cards[j].rating:
                    temp = self.cards[i]
                    self.cards[i] = self.cards[j]
                    self.cards[j] = temp
        return self.cards

    def generate_tournament_report(self) -> dict:
        return {
            'total_cards': len(self.cards),
            'matches_played': self.matches_played,
            'avg_rating': sum(self.rating_list) // len(self.rating_list),
            'platform_status': 'active'
        }
