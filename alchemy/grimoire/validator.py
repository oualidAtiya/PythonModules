def validate_ingredients(ingredients: str) -> str:
    g_list = ingredients.split()
    for g in g_list:
        if g.lower() not in ['fire', 'water', 'earth', 'air']:
            return f"{ingredients} - INVALID"
    return f"{ingredients} -  VALID"
