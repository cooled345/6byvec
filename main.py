import asyncio
import pprint
import signal
import subprocess
import sys

from loguru import logger

from src.bootstrap import bootstrap
from src.core.logger import setup_logger, set_stdout_logging_level

from src.core.automation.manager import AutomationManager

from src.chain_opera.banner import CHAIN_OPERA_BANNER
from src.settings import get_settings

version = "5.0"


async def shutdown(manager: AutomationManager):
    await manager.stop()


def signal_handler(manager: AutomationManager, sig, frame):
    asyncio.create_task(shutdown(manager))


async def main():
    # Check Python version
    if sys.version_info < (3, 11):
        logger.error(
            "Ошибка: Python 3.11 или выше требуется для запуска этого приложения."
        )
        logger.error(f"Текущая версия Python: {sys.version}")
        sys.exit(1)

    setup_logger()
    logger.info(CHAIN_OPERA_BANNER)
    logger.info(f"TDL Chain Opera v{version}")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "--upgrade", "certifi"]
        )
        logger.info("SSL Сертификаты обновлены")
    except subprocess.CalledProcessError as e:
        logger.warning(f"Warning: Could not upgrade certifi: {e}")

    settings = get_settings()
    logger.info(f"Загруженные настройки:\n{pprint.pformat(settings.model_dump())}")

    set_stdout_logging_level(debug=settings.debug)

    try:
        manager = await bootstrap()
    except Exception as e:
        logger.error(f"Ошибка запуска: {e}")
        return

    signal.signal(signal.SIGINT, lambda s, f: signal_handler(manager, s, f))

    await manager.start()


if __name__ == "__main__":
    asyncio.run(main())
