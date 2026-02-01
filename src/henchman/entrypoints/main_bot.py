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
                logger=ctx_obj.logger,
                token_database=tdb,
                subs=subs,
                client_id=ctx_obj.client_id,
                client_secret=ctx_obj.client_secret,
                bot_id=ctx_obj.bot_id,
                owner_id=ctx_obj.owner_id,
                components={
                    BasicComponent,
                },
            ) as bot:
                for pair in tokens:
                    await bot.add_token(*pair)

                await bot.start(load_tokens=False)

    try:
        asyncio.run(runner())
    except KeyboardInterrupt:
        ctx_obj.logger.warning("Shutting down due to KeyboardInterrupt")
