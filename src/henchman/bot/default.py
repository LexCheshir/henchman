from typing import Type

import asqlite
import twitchio
from twitchio import eventsub
from twitchio.ext import commands

from henchman.entrypoints import ContextObject


class SimpleBot(commands.AutoBot):
    def __init__(
        self,
        *,
        ctx_obj: ContextObject,
        token_database: asqlite.Pool,
        subs: list[eventsub.SubscriptionPayload],
        components: set[Type[commands.Component]] | None = None,
    ) -> None:
        self.logger = ctx_obj.logger
        self.token_database = token_database
        self.components = components if components is not None else set()

        super().__init__(
            client_id=ctx_obj.client_id,
            client_secret=ctx_obj.client_secret,
            bot_id=ctx_obj.bot_id,
            owner_id=ctx_obj.owner_id,
            prefix="!",
            subscriptions=subs,
            force_subscribe=True,
        )

    async def setup_hook(self) -> None:
        for component in self.components:
            await self.add_component(
                component(
                    bot=self,
                )
            )

    async def event_oauth_authorized(
        self, payload: twitchio.authentication.UserTokenPayload
    ) -> None:
        await self.add_token(payload.access_token, payload.refresh_token)

        if not payload.user_id:
            return

        if payload.user_id == self.bot_id:
            # We usually don't want subscribe to events on the bots channel...
            return

        # A list of subscriptions we would like to make to the newly authorized channel...
        subs: list[eventsub.SubscriptionPayload] = [
            eventsub.ChatMessageSubscription(
                broadcaster_user_id=payload.user_id, user_id=self.bot_id
            ),
        ]

        resp: twitchio.MultiSubscribePayload = await self.multi_subscribe(subs)
        if resp.errors:
            self.logger.warning(
                "Failed to subscribe to: %r, for user: %s", resp.errors, payload.user_id
            )

    async def add_token(
        self, token: str, refresh: str
    ) -> twitchio.authentication.ValidateTokenPayload:
        # Make sure to call super() as it will add the tokens interally and return us some data...
        resp: twitchio.authentication.ValidateTokenPayload = await super().add_token(
            token, refresh
        )

        # Store our tokens in a simple SQLite Database when they are authorized...
        query = """
        INSERT INTO tokens (user_id, token, refresh)
        VALUES (?, ?, ?)
        ON CONFLICT(user_id)
        DO UPDATE SET
            token = excluded.token,
            refresh = excluded.refresh;
        """

        async with self.token_database.acquire() as connection:
            await connection.execute(query, (resp.user_id, token, refresh))

        self.logger.info("Added token to the database for user: %s", resp.user_id)
        return resp

    async def event_ready(self) -> None:
        self.logger.info("Successfully logged in as: %s", self.bot_id)
