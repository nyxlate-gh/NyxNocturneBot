import profile
import time

from twitchio.ext import commands

from utils.storage import get_user, update_user
from utils.drops import give_item
from utils.items import get_item
from utils.gamble import roll_reward, MIN_GAMBLE


# Economy constants
DAILY_REWARD = 100
DAILY_COOLDOWN = 60 * 60 * 24  # 24 hours


class Economy(commands.Cog):
    """Commands related to Nyxium and the economy."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="balance", aliases=("bal",))
    async def balance(self, ctx):
        """Display a player's Nyxium balance."""

        profile = get_user(ctx.author.name)
        nyxium = profile.get("nyxium", 0)

        await ctx.send(
            f"🌙 {ctx.author.name}'s Balance | ✨ Nyxium: {nyxium}"
        )

    @commands.command()
    async def daily(self, ctx):
        """Claim the daily Nyxium reward."""

        profile = get_user(ctx.author.name)

        current_time = int(time.time())
        last_claim = profile.get("last_daily", 0)

        elapsed = current_time - last_claim

        if elapsed < DAILY_COOLDOWN:
            remaining = DAILY_COOLDOWN - elapsed

            hours = remaining // 3600
            minutes = (remaining % 3600) // 60

            await ctx.send(
                f"🌑 The night has already blessed you today. "
                f"Try again in {hours}h {minutes}m."
            )
            return

        profile["nyxium"] += DAILY_REWARD
        profile["last_daily"] = current_time

        update_user(ctx.author.name, profile)

        await ctx.send(
            f"🌙 The night blesses {ctx.author.name}...\n"
            f"✨ +{DAILY_REWARD} Nyxium!"
        )

    @commands.command()
    async def gamble(self, ctx, amount: int):
        """Gamble Nyxium for either items or more Nyxium."""

        profile = get_user(ctx.author.name)

        if amount < MIN_GAMBLE:
            await ctx.send(
                f"🌑 The minimum offering is ✨ {MIN_GAMBLE} Nyxium."
            )
            return

        if amount % MIN_GAMBLE != 0:
            await ctx.send(
                f"🌑 The Moon Goddess accepts offerings only in multiples of {MIN_GAMBLE} Nyxium."
            )
            return

        if profile["nyxium"] < amount:
            await ctx.send(
                "🌑 You do not possess enough Nyxium."
            )
            return

        # Deduct wager
        profile["nyxium"] -= amount

        reward = roll_reward(amount)

        if reward["type"] == "item":
            item_id = reward["item_id"]

            give_item(ctx.author.name, item_id)

            # Reload the profile because give_item() already updated the inventory
            profile = get_user(ctx.author.name)

            item = get_item(item_id)

            update_user(ctx.author.name, profile)

            await ctx.send(
                f"🌙 {ctx.author.name} offered ✨{amount} Nyxium and received "
                f"{item['emoji']} {item['name']} [{item['rarity']}]!"
            )

            return

        nyxium = reward["amount"]

        profile["nyxium"] += nyxium

        update_user(ctx.author.name, profile)

        if nyxium == 0:
            await ctx.send(
                f"🌑 {ctx.author.name} offered ✨{amount} Nyxium, but the night remained silent..."
            )
        else:
            await ctx.send(
                f"🌙 {ctx.author.name} offered ✨{amount} Nyxium and received ✨{nyxium} Nyxium!"
            )


def prepare(bot):
    bot.add_cog(Economy(bot))