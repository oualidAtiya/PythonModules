def count_items(inventories: dict) -> int:
    count = 0
    unique_items = set()
    for i in inventories.values():
        for j, v in i.items():
            count += v.get('quantity')
            unique_items.add(j)
    print(f"Total items in inventory: {count}")
    print(f"Unique item types: {len(unique_items)}\n")
    return count


def count_percentages(inventories: dict, total_items: int) -> dict:
    items = {}
    for i in inventories.values():
        for j, v in i.items():
            # print(j, v)
            if j not in items:
                items.update({j: v.get('quantity')})
            else:
                items.update({j: items.get(j) + v.get('quantity')})

    for k, v in items.items():
        percentage = (v / total_items) * 100
        items.update({k: {"units": v, "percentage": percentage}})
        print(f"{k}: {v} units ({percentage:.1f}%)")
    return items


def ft_inventory_system() -> None:
    inventories = {
        "alice": {
            "sword": {
                "category": "scarce",
                "type": "rare",
                "quantity": 1,
                "value": 500
            },
            "potion": {
                "category": "scarce",
                "type": "common",
                "quantity": 5,
                "value": 50
            },
            "shield": {
                "category": "moderate",
                "type": "uncommon",
                "quantity": 1,
                "value": 200
            }
        },
        "bob": {
            "magic_ring": {
                "category": "scarce",
                "type": "rare",
                "quantity": 1,
                "value": 50
            },
            "shield": {
                "category": "moderate",
                "type": "uncommon",
                "quantity": 1,
                "value": 200
            }
        }
    }
    print("=== Inventory System Analysis ===")
    total_items = count_items(inventories)
    print("=== Current Inventory ===")
    items = count_percentages(inventories, total_items)
    print("\n=== Inventory Statistics ===")
    most_least_abundant(items)
    print("\n=== Item Categories ===")
    display_item_categories(inventories)
    print("\n=== Management Suggestions ===")
    # print(items)
    print("Restock needed: ", end="")
    restock_items = [k for k, v in items.items() if v.get('units') <= 1]
    print(restock_items)
    print("\n=== Dictionary Properties Demo ===")
    dict_keys = [j for k in inventories.values() for j in k.keys()]
    dict_values = [
        j.get('quantity') for k in inventories.values() for j in k.values()
    ]
    print("Dictionary keys: ", dict_keys)
    print("Dictionary values: ", dict_values)
    print("Sample lookup - 'sword' in inventory: ", end="")
    print(f"{lookup_for_item(inventories, 'sword')}")


def lookup_for_item(inventories: dict, item: str) -> bool:
    for v in inventories.values():
        for i in v.keys():
            if i == item:
                return True
    return False


def display_item_categories(inventories: dict) -> None:
    moderate = {}
    scarce = {}
    for i in inventories.values():
        for k, j in i.items():
            if j.get("category") == 'moderate':
                if k in moderate:
                    moderate.update({k: moderate.get(k) + j.get('quantity')})
                else:
                    moderate.update({k: j.get('quantity')})
            elif j.get("category") == 'scarce':
                if k in scarce:
                    scarce.update({k: scarce.get(k) + j.get('quantity')})
                else:
                    scarce.update({k: j.get('quantity')})
    print("Moderate: ", moderate)
    print("Scarce: ", scarce)


def most_least_abundant(items: dict) -> None:
    most_abundant = None
    biggest_percentage = -1
    least_abundant = None
    lowest_percentage = 101
    for k, v in items.items():
        p = v.get('percentage')
        if p > biggest_percentage:
            most_abundant = {k: v}
            biggest_percentage = p
        if p < lowest_percentage:
            least_abundant = {k: v}
            lowest_percentage = p
    u = list(most_abundant.values())[0]
    n = list(most_abundant.keys())[0]
    print(f"Most abundant: {n} ({u.get('units')} units)")
    u = list(least_abundant.values())[0]
    n = list(least_abundant.keys())[0]
    print(f"Least abundant: {n} ({u.get('units')} units)")


try:
    ft_inventory_system()
except Exception as e:
    print(e)
