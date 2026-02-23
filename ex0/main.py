from .CreatureCard import CreatureCard

print("\n=== DataDeck Card Foundation ===\n")
print("\nTesting Abstract Base Class Design:\n")
fire_dragon = CreatureCard('Fire Dragon', 5, 'Legendary', 7, 5)
print(fire_dragon.get_card_info(), end="\n\n")

game_state = {'available_mana': 6}
play_result = fire_dragon.play(game_state)
print(f"Playing {fire_dragon.name} with {game_state['available_mana']} "
      "mana available:")
print("Playable:", fire_dragon.is_playable(game_state['available_mana']))
print("Play Result:", play_result)

goblin_warrior = CreatureCard('Goblin Warrior', 1, 'Common', 2, 1)
attack_result = fire_dragon.attack_target(goblin_warrior)
print(attack_result)

print("\nTesting insufficient mana (3 available):")
print(f"Playable: {fire_dragon.is_playable(3)}\n")
print("Abstract pattern successfully demonstrated!")
