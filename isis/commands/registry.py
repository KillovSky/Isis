"""Registro de comandos."""
from dataclasses import dataclass
from typing import Callable

from ..iris import IrisClient, Message

Handler = Callable[[IrisClient, Message], None]


@dataclass(frozen=True)
class Command:
    handler: Handler
    owner_only: bool


COMMANDS: dict[str, Command] = {}


def command(name: str, *, owner_only: bool = False) -> Callable[[Handler], Handler]:
    def register(handler: Handler) -> Handler:
        COMMANDS[name] = Command(handler, owner_only)
        return handler

    return register
