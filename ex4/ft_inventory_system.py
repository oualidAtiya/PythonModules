def count_items(inventories):
    count = 0
    unique_items = set()
    for i in inventories.values():
        count += len(i.values())
        for j in i.keys():
            unique_items.add(j)
    print(f"Total items in inventory: {count}")
    print(f"Unique item types: {len(unique_items)}\n")
    return count


def count_percentages(inventories, total_items):
    items = {}
    for i in inventories.values():
        for j in i.keys():
            if j not in items:
                items.update({j: 1})
            else:
                items.update({j: items.get(j) + 1})

    for k, v in items.items():
        percentage = (v / total_items) * 100
        items.update({k: {"units": v, "percentage": percentage}})
        print(f"{k}: {v} units ({percentage}%)")
    return items


def ft_inventory_system():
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
    print("???")
    print("\n=== Dictionary Properties Demo ===")
    dict_keys = [j for k in inventories.values() for j in k.keys()]
    dict_values = [
        j.get('quantity') for k in inventories.values() for j in k.values()
    ]
    print("Dictionary keys: ", dict_keys)
    print("Dictionary values: ", dict_values)
    print("Sample lookup - 'sword' in inventory: ", end="")
    print(f"{lookup_for_item(inventories, 'sword')}")


def lookup_for_item(inventories, item):
    for v in inventories.values():
        for i in v.keys():
            if i == item:
                return True
    return False


def display_item_categories(inventories):
    moderate = {}
    scarce = {}
    for i in inventories.values():
        for k, j in i.items():
            if j.get("category") == 'moderate':
                if k in moderate:
                    moderate.update({k: moderate.get(k) + 1})
                else:
                    moderate.update({k: 1})
            elif j.get("category") == 'scarce':
                if k in moderate:
                    scarce.update({k: scarce.get(k) + 1})
                else:
                    scarce.update({k: 1})
    print("Moderate: ", moderate)
    print("Scarce: ", scarce)


def most_least_abundant(items):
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
