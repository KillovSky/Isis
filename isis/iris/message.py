from dataclasses import dataclass
from typing import Any

from ..config import Config


def _number(jid: str) -> str:
    return jid.split("@")[0].split(":")[0]


@dataclass(frozen=True)
class Message:
    """Mensagem recebida. `data` é o evento original da Iris."""

    data: dict[str, Any]
    prefix: str
    command: str
    arg: str
    is_owner: bool

    @classmethod
    def parse(cls, data: dict[str, Any], config: Config) -> "Message":
        body = data.get("body") or ""
        prefix = next((p for p in config.prefixes if body.startswith(p)), "")
        words = body[len(prefix):].split(maxsplit=1) if prefix else []
        sender = _number(data.get("senderId", ""))
        return cls(
            data=data,
            prefix=prefix,
            command=words[0].lower() if words else "",
            arg=words[1] if len(words) > 1 else "",
            is_owner=any(_number(owner) == sender for owner in config.owners),
        )

    @property
    def id(self) -> str:
        return self.data["id"]

    @property
    def chat_id(self) -> str:
        return self.data["chatId"]

    @property
    def sender_id(self) -> str:
        return self.data["senderId"]

    @property
    def body(self) -> str:
        return self.data.get("body") or ""

    @property
    def key(self) -> dict[str, Any]:
        return self.data["key"]

    @property
    def is_group(self) -> bool:
        return self.data.get("isGroup", False)

    @property
    def from_me(self) -> bool:
        return self.data.get("fromMe", False)

    def env(self) -> dict[str, Any]:
        return {
            **self.data,
            "isCmd": bool(self.command),
            "prefix": self.prefix,
            "command": self.command,
            "arg": self.arg,
            "args": self.arg.split(),
            "isOwner": self.is_owner,
        }
