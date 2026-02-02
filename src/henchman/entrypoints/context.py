import logging

from pydantic import BaseModel, ConfigDict


class ContextObject(BaseModel):
    logger: logging.Logger
    client_id: str
    client_secret: str
    bot_id: str
    owner_id: str
    cred_login: str

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )
