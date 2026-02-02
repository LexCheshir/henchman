import twitchio
from twitchio.ext import commands


class ListenerComponent(commands.Component):
    def __init__(self, *args, bot: commands.AutoBot, **kwargs) -> None:
        self.bot = bot
        self.owner = bot.create_partialuser(user_id=bot.owner_id)

    @commands.Component.listener()
    async def event_message(self, payload: twitchio.ChatMessage) -> None:
        print(f"[{payload.broadcaster.name}] - {payload.chatter.name}: {payload.text}")
        if payload.chatter.id == self.bot.bot_id:
            return
        await self.owner.send_message(
            sender=self.bot.user,
            message=f"Message from {payload.chatter.name}: {payload.text}",
        )
