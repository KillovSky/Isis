"""Cliente REST autenticado, guiado pelo catálogo settings/endpoints.json."""
import json
import threading
from typing import Any, Mapping
from urllib.parse import quote

import requests
import urllib3

from ..config import SETTINGS, Config
from .message import Message


class AuthError(Exception):
    """Credenciais recusadas. Repetir a tentativa faz a Iris bloquear o IP."""


class IrisClient:
    def __init__(self, config: Config):
        self.config = config
        self.session_id: str | None = None
        self._actions = json.loads((SETTINGS / "endpoints.json").read_text(encoding="utf-8"))
        self._lock = threading.Lock()
        if not config.verify_tls:
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    def login(self, stale: str | None = None) -> str:
        """Devolve a sessão atual, renovando-a se for igual a `stale`."""
        with self._lock:
            if self.session_id and self.session_id != stale:
                return self.session_id
            if not self.config.password:
                raise AuthError("Defina IRIS_PASSWORD ou iris.password no config.json.")
            response = self._send("POST", "/login", json={
                "username": self.config.username, "password": self.config.password})
            if response.status_code == 401:
                raise AuthError(f"Login recusado pela Iris: {response.text}")
            response.raise_for_status()
            self.session_id = response.json()["sessionId"]
            return self.session_id

    def api(self, action: str, params: Mapping[str, Any] | None = None) -> Any:
        """Executa uma ação (ver docs/PARAMETROS.md). `media` devolve bytes."""
        method, path, payload = self._prepare(action, params or {})
        session = self.session_id or self.login()
        response = self._send(method, path, session, **payload)
        if response.status_code == 401:
            response = self._send(method, path, self.login(stale=session), **payload)
        if not response.ok:
            raise RuntimeError(f"{action}: HTTP {response.status_code} {response.text[:300]}")
        return response.content if action == "media" else response.json()

    def reply(self, message: Message, text: str) -> Any:
        return self.api("send", {
            "chatId": message.chat_id,
            # Caractere invisível: impede um parceiro de reagir a respostas.
            "text": "\u200b" + text,
            "quotedMsgKey": message.key,
            "quotedBody": message.body,
            "senderParticipant": message.sender_id,
        })

    def _prepare(self, action: str, params: Mapping[str, Any]) -> tuple[str, str, dict]:
        spec = self._actions.get(action)
        if spec is None:
            raise ValueError(f"Ação desconhecida: {action}")
        permission = spec["permission"]
        if permission and not self.config.allows(permission):
            raise PermissionError(f"'{action}' exige permissions.{permission} no config.json")

        params = {key: value for key, value in params.items() if value is not None}
        if missing := [key for key in spec["required"] if key not in params]:
            raise ValueError(f"'{action}' exige: {', '.join(missing)}")

        path = spec["path"]
        for key in list(params):
            if (mark := f"{{{key}}}") in path:
                path = path.replace(mark, quote(str(params.pop(key)), safe=""))
        target = "params" if spec["method"] in ("GET", "DELETE") else "json"
        return spec["method"], path, {target: params}

    def _send(self, method: str, path: str, session: str | None = None,
              **payload: Any) -> requests.Response:
        headers = {"Authorization": f"Bearer {session}"} if session else {}
        return requests.request(
            method, self.config.url + path, headers=headers, timeout=60,
            verify=self.config.verify_tls, allow_redirects=False, **payload,
        )
