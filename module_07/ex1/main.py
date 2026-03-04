from .SpellCard import SpellCard
from .ArtifactCard import ArtifactCard
from .Deck import Deck
from ex0.CreatureCard import CreatureCard


print("\n=== DataDeck Deck Builder ===\n")
print("Building deck with different card types...")
creature_card = CreatureCard('Fire Dragon', 5, 'Legendary', 7, 5)
spell_card = SpellCard('Lightning Bolt', 3, 'Common',
                       'Deal 3 damage to target')
artifact_card = ArtifactCard('Mana Crystal', 2, 'Legendary', 5,
                             'Permanent: +1 mana per turn')
deck = Deck()
deck.add_card(creature_card)
deck.add_card(spell_card)
deck.add_card(artifact_card)
print("Deck stats:", deck.get_deck_stats())

print("\nDrawing and playing cards:\n")
deck.shuffle()
while deck.cards:
    card = deck.draw_card()
    result = card.play({'available_mana': 9})
    print(result, end="\n\n")

print("Polymorphism in action: Same interface, different card behaviors!")
