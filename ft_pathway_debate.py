from alchemy.transmutation.basic import lead_to_gold, stone_to_gem
from alchemy.transmutation.advanced import philosophers_stone, elixir_of_life
import alchemy.transmutation as t


def main() -> None:
    print("\n=== Pathway Debate Mastery ===\n")
    print("Testing Absolute Imports (from basic.py):")
    print("lead_to_gold():", lead_to_gold())
    print("stone_to_gem():", stone_to_gem())

    print("\nTesting Relative Imports (from advanced.py):")
    print("philosophers_stone():", philosophers_stone())
    print("elixir_of_life():", elixir_of_life())

    print("\nTesting Package Access")
    print("alchemy.transmutation.lead_to_gold():", t.lead_to_gold())
    print("alchemy.transmutation.philosophers_stone(): ", end="")
    print(t.philosophers_stone())

    print("\nBoth pathways work! Absolute: clear, Relative: concise")


if __name__ == '__main__':
    main()
