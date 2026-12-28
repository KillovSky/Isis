import json

from ..iris import IrisClient, Message
from .registry import COMMANDS, command


@command("pymenu")
def menu(client: IrisClient, message: Message) -> None:
    names = "\n".join(message.prefix + name for name in COMMANDS)
    client.reply(message, f"Comandos Ísis:\n{names}")


@command("pyping")
def ping(client: IrisClient, message: Message) -> None:
    client.api("react", {
        "chatId": message.chat_id,
        "msgId": message.id,
        "emoji": "🏓",
        "remoteJid": message.key["remoteJid"],
        "senderId": message.sender_id,
    })
    client.reply(message, "Pong! (Python)")


@command("pyenv")
def show_env(client: IrisClient, message: Message) -> None:
    client.reply(message, json.dumps(message.env(), ensure_ascii=False, indent=2)[:3500])


@command("pygrupo")
def group_info(client: IrisClient, message: Message) -> None:
    if not message.is_group:
        client.reply(message, "Use em um grupo.")
        return
    group = client.api("group", {"chatId": message.chat_id})["group"]
    client.reply(message, "{name}: {memberCount} membros, prefixo {prefix}".format(**group))
