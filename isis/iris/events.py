"""Eventos da Iris via Socket.IO (Engine.IO v4 sobre WebSocket)."""
import json
import logging
import ssl
import time
from typing import Any, Callable, Iterator

import websocket

from .client import AuthError, IrisClient

log = logging.getLogger(__name__)


def listen(client: IrisClient, on_message: Callable[[dict[str, Any]], None]) -> None:
    """Entrega cada mensagem recebida, reconectando com espera exponencial."""
    delay = 1
    while True:
        try:
            for payload in _stream(client):
                delay = 1
                on_message(payload)
        except AuthError:
            raise
        except Exception as error:
            log.warning("Sem conexão (%s). Nova tentativa em %ss.", error, delay)
            time.sleep(delay)
            delay = min(delay * 2, 60)


def _stream(client: IrisClient) -> Iterator[dict[str, Any]]:
    # A Iris pode ter reiniciado desde a última conexão, então a sessão é renovada.
    session = client.login(stale=client.session_id)
    url = client.config.url.replace("http", "ws", 1) + "/socket.io/?EIO=4&transport=websocket"
    tls = {} if client.config.verify_tls else {"cert_reqs": ssl.CERT_NONE, "check_hostname": False}
    socket = websocket.create_connection(
        url, cookie=f"terminal_sid={session}", sslopt=tls, timeout=90, suppress_origin=True)
    try:
        while frame := socket.recv():
            if frame.startswith("0"):
                socket.send("40")
            elif frame == "2":
                socket.send("3")
            elif frame.startswith("40"):
                log.info("Conectado à Iris.")
            elif frame.startswith(("41", "44")):
                break
            elif frame.startswith("42"):
                event, *data = json.loads(frame[2:])
                if event == "error":
                    break
                if event == "whatsapp:message":
                    yield data[0]
        raise ConnectionError("conexão encerrada pela Iris")
    finally:
        socket.close()
