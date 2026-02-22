from .EliteCard import EliteCard


print("=== DataDeck Ability System ===")
print("EliteCard capabilities:")
elit_card = EliteCard('name', 10, 'Common', 8, 9)
enemy = EliteCard('Enemy', 2, 'Common', 3, 5)
bases = elit_card.__class__.__bases__
for base in bases:
    print('-', base.__name__, [m for m in dir(base) if not m.startswith('_')])

print("\nPlaying Arcane Warrior (Elite Card):\n")
print("Combat phase:")
attack_result = elit_card.attack(enemy)
print("Attack result:", attack_result)
defense_result = elit_card.defend(10)
print("Defense result:", defense_result)
print("Magic phase:")
spell_cast_result = elit_card.cast_spell('Arcane Warrior',
                                         ['Enemy1', 'Enemy2'])
print("Spell cast:", spell_cast_result)
mana_result = elit_card.channel_mana(3)
print("Mana channe:", mana_result)
print("\nMultiple interface implementation successful!")
