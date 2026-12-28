import logging
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from .commands import dispatch
from .config import Config
from .iris import AuthError, IrisClient, Message, listen
from .update import check_for_update

log = logging.getLogger("isis")


def _watch_updates(interval: int) -> None:
    while True:
        check_for_update()
        time.sleep(interval)


def run() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    config = Config.load()
    client = IrisClient(config)
    if config.update_interval > 0:
        threading.Thread(target=_watch_updates, args=(config.update_interval,), daemon=True).start()

    def handle(payload: dict) -> None:
        try:
            message = Message.parse(payload, config)
            if not message.from_me or (config.from_me and not payload.get("body", "").startswith("\u200b")):
                dispatch(client, message)
        except Exception:
            log.exception("Erro ao processar a mensagem")

    with ThreadPoolExecutor(max_workers=4) as pool:
        try:
            listen(client, lambda payload: pool.submit(handle, payload))
        except AuthError as error:
            log.error("%s", error)
            raise SystemExit(1) from error
        except KeyboardInterrupt:
            log.info("Encerrando.")
