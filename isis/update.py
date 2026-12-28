import json
import logging

import requests

from .config import ROOT

REMOTE = "https://raw.githubusercontent.com/KillovSky/Isis/main/package.json"
log = logging.getLogger(__name__)


def check_for_update() -> None:
    try:
        local = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        remote = requests.get(REMOTE, timeout=10).json()
        if any(local[key] != remote[key] for key in ("version", "build_date", "build_name")):
            log.info("Versão publicada: %s (%s) %s",
                     remote["version"], remote["build_name"], remote["homepage"])
    except (OSError, ValueError, KeyError, requests.RequestException) as error:
        log.warning("Não foi possível verificar a versão: %s", error)
