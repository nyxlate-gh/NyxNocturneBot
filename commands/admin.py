from twitchio.ext import commands

from config import CHANNEL_NAME
from utils.storage import get_user, update_user
from utils.drops import give_item


class Admin(commands.Cog):
    """Broadcaster-only admin commands."""

    def __init__(self, bot):
        self.bot = bot

    def is_broadcaster(self, ctx):
        """Check if the command was used by the broadcaster."""
        return ctx.author.name.lower() == CHANNEL_NAME.lower()

    async def check_broadcaster(self, ctx):
        """Allow only the broadcaster to use admin commands."""
        if self.is_broadcaster(ctx):
            return True

        await ctx.send(
            "🌑 You do not possess the authority to command the night."
        )
        return False

    @commands.command()
    async def setnyxium(self, ctx, username: str, amount: int):
        """Set a player's Nyxium."""

        if not await self.check_broadcaster(ctx):
            return

        profile = get_user(username)
        profile["nyxium"] = amount

        update_user(username, profile)

        await ctx.send(
            f"✨ {username} has recieved {amount} Nyxium from Nyx."
        )

    @commands.command()
    async def giveitem(self, ctx, username: str, item_id: str, amount: int = 1):
        """Give an item to a player."""

        if not await self.check_broadcaster(ctx):
            return

        if amount <= 0:
            await ctx.send("⚠️ Amount must be greater than 0.")
            return

        for _ in range(amount):
            give_item(username, item_id)

        await ctx.send(
            f"🎁 Gave {amount}× {item_id} to {username}."
        )

    @commands.command()
    async def resetdaily(self, ctx, username: str):
        """Reset a player's daily cooldown."""

        if not await self.check_broadcaster(ctx):
            return

        profile = get_user(username)
        profile["last_daily"] = 0

        update_user(username, profile)

        await ctx.send(
            f"🌙 Reset {username}'s daily cooldown."
        )

    @commands.command()
    async def resetchatreward(self, ctx, username: str):
        """Reset a player's chat reward cooldown."""

        if not await self.check_broadcaster(ctx):
            return

        profile = get_user(username)
        profile["last_chat_reward"] = 0

        update_user(username, profile)

        await ctx.send(
            f"💬 Reset {username}'s chat reward cooldown."
        )

    @commands.command()
    async def setlevel(self, ctx, username: str, level: int):
        """Set a player's level."""

        if not await self.check_broadcaster(ctx):
            return

        profile = get_user(username)
        profile["level"] = level

        update_user(username, profile)

        await ctx.send(
            f"⭐ {username} is now level {level}."
        )

    @commands.command()
    async def clearinventory(self, ctx, username: str):
        """Clear a player's inventory."""

        if not await self.check_broadcaster(ctx):
            return

        profile = get_user(username)
        profile["inventory"] = {}

        update_user(username, profile)

        await ctx.send(
            f"🗑 Cleared {username}'s inventory."
        )


def prepare(bot):
    bot.add_cog(Admin(bot))