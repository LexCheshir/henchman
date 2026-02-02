import asyncio
import logging

import asqlite
import twitchio

from henchman.bot import SimpleBot
from henchman.components import BasicComponent
from henchman.db import setup_database
from henchman.entrypoints import ContextObject


def main(ctx_obj: ContextObject) -> None:
    twitchio.utils.setup_logging(level=logging.INFO)

    async def runner() -> None:
        async with asqlite.create_pool("tokens.db") as tdb:
            tokens, subs = await setup_database(tdb, bot_id=ctx_obj.bot_id)

            async with SimpleBot(
                ctx_obj=ctx_obj,
                token_database=tdb,
                subs=subs,
                components={
                    BasicComponent,
                    # ListenerComponent,
                },
            ) as bot:
                for pair in tokens:
                    await bot.add_token(*pair)

                await bot.start(load_tokens=False)

    try:
        asyncio.run(runner())
    except KeyboardInterrupt:
        ctx_obj.logger.warning("Shutting down due to KeyboardInterrupt")
