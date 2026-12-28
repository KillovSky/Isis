"""Despacho de comandos."""
from ..iris import IrisClient, Message
from . import general, owner  # noqa: F401  (o import registra os comandos)
from .registry import COMMANDS

TRIGGERS = ("python test 123 +@", "pythontest123+@")


def dispatch(client: IrisClient, message: Message) -> None:
    if any(trigger in message.body.lower() for trigger in TRIGGERS):
        client.reply(message, "✔️ OK!")
        return
    if not message.command:
        return

    entry = COMMANDS.get(message.command)
    if entry is None:
        if client.config.unknown_reply:
            client.reply(message, "Esse comando não existe ainda!")
        return
    if entry.owner_only and not message.is_owner:
        return

    try:
        entry.handler(client, message)
    except Exception as error:
        client.reply(message, f"❌ {error}"[:500])

