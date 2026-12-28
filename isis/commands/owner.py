import json
import subprocess
import sys

from ..iris import IrisClient, Message
from .registry import command


@command("pyapi", owner_only=True)
def raw_api(client: IrisClient, message: Message) -> None:
    """!pyapi <ação> {json}"""
    action, _, params = message.arg.partition(" ")
    result = client.api(action, json.loads(params or "{}"))
    text = f"{len(result)} bytes" if isinstance(result, bytes) else json.dumps(result, ensure_ascii=False)
    client.reply(message, text[:3500])


@command("evalpy", owner_only=True)
def evaluate(client: IrisClient, message: Message) -> None:
    if not client.config.allows("eval"):
        client.reply(message, "Eval desativado (permissions.eval).")
        return
    process = subprocess.run(
        [sys.executable, "-c", message.arg], capture_output=True, text=True, timeout=30, check=False)
    client.reply(message, (process.stdout + process.stderr)[:3500] or "(sem saída)")
