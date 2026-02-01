import random

import twitchio
from twitchio.ext import commands


class BasicComponent(commands.Component):
    # An example of a Component with some simple commands and listeners
    # You can use Components within modules for a more organized codebase and hot-reloading.

    def __init__(self, *args, bot: commands.AutoBot, **kwargs) -> None:
        self.bot = bot
        self.owner = bot.create_partialuser(user_id=bot.owner_id)

    # An example of listening to an event
    # We use a listener in our Component to display the messages received.
    @commands.Component.listener()
    async def event_message(self, payload: twitchio.ChatMessage) -> None:
        print(f"[{payload.broadcaster.name}] - {payload.chatter.name}: {payload.text}")
        # this thing is recursive as is
        # await self.owner.send_message(
        #     sender=self.bot.user,
        #     message=f"Message from {payload.chatter.name}: {payload.text}",
        # )

    # @commands.command()
    # async def test(self, ctx: commands.Context, id: str) -> None:
    #     await ctx.chatter.send_shoutout(to_broadcaster=id, moderator=id)
    #     await ctx.send(
    #         f"There should be a shoutout for {ctx.chatter}, if no smth went wrong."
    #     )

    @commands.command()
    async def hi(self, ctx: commands.Context) -> None:
        await ctx.reply(f"Hi {ctx.chatter}!")

    @commands.command()
    async def say(self, ctx: commands.Context, *, message: str) -> None:
        await ctx.send(message)

    @commands.command()
    async def add(self, ctx: commands.Context, left: int, right: int) -> None:
        await ctx.reply(f"{left} + {right} = {left + right}")

    @commands.command()
    async def choice(self, ctx: commands.Context, *choices: str) -> None:
        await ctx.reply(
            f"You provided {len(choices)} choices, I choose: {random.choice(choices)}"
        )

    @commands.command(aliases=["thanks", "thank"])
    async def give(
        self,
        ctx: commands.Context,
        user: twitchio.User,
        amount: int,
        *,
        message: str | None = None,
    ) -> None:
        msg = f"with message: {message}" if message else ""
        await ctx.send(
            f"{ctx.chatter.mention} gave {amount} thanks to {user.mention} {msg}"
        )

    @commands.group(invoke_fallback=True)
    async def socials(self, ctx: commands.Context) -> None:
        await ctx.send("discord.gg/..., youtube.com/..., twitch.tv/...")

    @socials.command(name="discord")
    async def socials_discord(self, ctx: commands.Context) -> None:
        await ctx.send("discord.gg/...")
