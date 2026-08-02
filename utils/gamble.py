import random

from utils.items import load_items

MIN_GAMBLE = 250

ITEM_REWARD_CHANCE = 65
NYXIUM_REWARD_CHANCE = 35

RARITY_WEIGHTS = {
    "Common": 45,
    "Uncommon": 30,
    "Rare": 15,
    "Epic": 8,
    "Legendary": 2,
}

NYXIUM_MULTIPLIERS = [
    (0, 25),      # Lose everything
    (0.5, 25),    # Half back
    (1, 20),      # Break even
    (2, 20),      # Double
    (4, 10),      # Jackpot
]


def get_items_by_rarity(rarity):
    """Return all item IDs of a given rarity."""

    items = load_items()

    return [
        item_id
        for item_id, item in items.items()
        if item["rarity"] == rarity
    ]


def roll_reward(wager):
    """Return either an item reward or a Nyxium reward."""

    reward_type = random.choices(
        ["item", "nyxium"],
        weights=[ITEM_REWARD_CHANCE, NYXIUM_REWARD_CHANCE],
        k=1,
    )[0]

    if reward_type == "item":
        rarity = random.choices(
            list(RARITY_WEIGHTS.keys()),
            weights=list(RARITY_WEIGHTS.values()),
            k=1,
        )[0]

        item_id = random.choice(get_items_by_rarity(rarity))

        return {
            "type": "item",
            "item_id": item_id,
        }

    multiplier = random.choices(
        [x[0] for x in NYXIUM_MULTIPLIERS],
        weights=[x[1] for x in NYXIUM_MULTIPLIERS],
        k=1,
    )[0]

    return {
        "type": "nyxium",
        "amount": int(wager * multiplier),
    }