def healing_potion() -> str:
    from .elements import create_fire, create_water
    return (f"Healing potion brewed with {create_fire()}"
            f"and {create_water()}")


def strength_potion() -> str:
    from .elements import create_fire, create_earth
    return (f"Strength potion brewed with {create_earth()}"
            f" and {create_fire()}")


def invisibility_potion() -> str:
    from .elements import create_air, create_water
    return (f"Invisibility potion brewed with {create_air()}"
            f"and {create_water()}")


def wisdom_potion() -> str:
    from .elements import create_earth, create_water, create_fire, create_air
    return (f"Wisdom potion brewed with all elements: {create_earth()}"
            f"{create_air()} {create_fire} {create_water()}")
