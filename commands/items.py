from twitchio.ext import commands

from utils.items import get_item, load_items


RARITY_ICONS = {
    "Common": "⚪",
    "Uncommon": "🟢",
    "Rare": "🔵",
    "Epic": "🟣",
    "Legendary": "🟠"
}

RARITY_ORDER = [
    "Common",
    "Uncommon",
    "Rare",
    "Epic",
    "Legendary"
]


class Items(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def catalog(self, ctx):
        """Display every obtainable item."""

        items = load_items()

        sections = []

        for rarity in RARITY_ORDER:
            rarity_items = []

            for item in items.values():
                if item["rarity"] == rarity:
                    rarity_items.append(
                        f"{item['emoji']} {item['name']}"
                    )

            if rarity_items:
                sections.append(
                    f"{RARITY_ICONS[rarity]} {rarity}\n"
                    + "\n".join(rarity_items)
                )

        await ctx.send(
            "📖 Lunar Codex\n\n" + "\n\n".join(sections)
        )

    @commands.command()
    async def inspect(self, ctx, *, item_id: str = None):
        """Inspect a specific item."""

        if item_id is None:
            await ctx.send("Usage: !inspect <item>")
            return

        item = get_item(item_id.lower())

        if item is None:
            await ctx.send("🌙 That item doesn't exist.")
            return

        await ctx.send(
            f"{item['emoji']} {item['name']} {RARITY_ICONS[item['rarity']]} {item['rarity']}\n"
            f"📝 {item['description']}\n"
            f"✨ Value: {item['value']} Nyxium\n"
            f"💰 Sellable: {'Yes' if item['sellable'] else 'No'}\n"
            f"🛒 Buyable: {'Yes' if item['buyable'] else 'No'}"
        )


def prepare(bot):
    bot.add_cog(Items(bot))