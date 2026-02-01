import twitchio

from henchman.entrypoints import ContextObject


async def main(ctx_obj: ContextObject) -> None:
    async with twitchio.Client(
        client_id=ctx_obj.client_id,
        client_secret=ctx_obj.client_secret,
    ) as client:
        await client.login()
        user = await client.fetch_users(logins=["LexCheshir", "LexPlural"])
        for u in user:
            print(f"User: {u.name} - ID: {u.id}")
