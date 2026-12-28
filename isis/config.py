import json
import os
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SETTINGS = ROOT / "settings"


@dataclass(frozen=True)
class Config:
    url: str
    username: str
    password: str
    verify_tls: bool
    prefixes: tuple[str, ...]
    owners: tuple[str, ...]
    unknown_reply: bool
    from_me: bool
    permissions: dict[str, bool]
    update_interval: int

    @classmethod
    def load(cls, path: Path = SETTINGS / "config.json") -> "Config":
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        iris, commands = data["iris"], data["commands"]

        def setting(key: str) -> str:
            return os.environ.get(f"IRIS_{key.upper()}") or iris[key]

        return cls(
            url=setting("url").rstrip("/"),
            username=setting("username"),
            password=setting("password"),
            verify_tls=iris["verifyTls"],
            prefixes=tuple(filter(None, commands["prefixes"])),
            owners=tuple(commands["owners"]),
            unknown_reply=commands["unknownReply"],
            from_me=commands.get("fromMe") is True,
            permissions=data["permissions"],
            update_interval=data["updates"]["intervalSeconds"],
        )

    def allows(self, permission: str) -> bool:
        return self.permissions.get(permission) is True
