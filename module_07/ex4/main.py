from .TournamentPlatform import TournamentPlatform
from .TournamentCard import TournamentCard


print("\n=== DataDeck Tournament Platform ===\n")
print("\nRegistering Tournament Cards...")

t_fire = TournamentCard("Fire Dragon", 10, "Common", "dragon_001", 1200, 7, 3)
t_ice = TournamentCard("Ice Wizard", 10, "Common", "wizard_001", 1150, 6, 3)
t_platform = TournamentPlatform()
print(t_platform.register_card(t_fire))
print("- Interfaces:", [c.__name__ for c in t_fire.__class__.__bases__])
print("- Rating:", t_fire.rating)
print(f"- Record: {t_fire.win_record}-{t_fire.lose_record}")

print(t_platform.register_card(t_ice))
print("- Interfaces:", [c.__name__ for c in t_ice.__class__.__bases__])
print("- Rating:", t_ice.rating)
print(f"- Record: {t_ice.win_record}-{t_ice.lose_record}")

print("\nCreating tournament match...")
result = t_platform.create_match('dragon_001', 'wizard_001')
print("Match result:", result)
for rank, card in enumerate(t_platform.get_leaderboard(), 1):
    info = card.get_rank_info()
    print(f"{rank}. {info.get('name')} - Rating: {info.get('rating')}"
          f" ({info.get('win_record')}-{info.get('lose_record')})")

platform_report = t_platform.generate_tournament_report()
print("\nPlatform Report:", platform_report)
print("\n=== Tournament Platform Successfully Deployed! ===")
print("All abstract patterns working together harmoniously!")
