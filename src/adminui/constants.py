import logging
import os
from pathlib import Path

from offspot_config.constants import BRIDGE_SOCKET as OC_BRIDGE_SOCKET
from offspot_config.constants import DOCKER_COMPOSE_PATH as OC_DOCKER_COMPOSE_PATH
from offspot_config.constants import HOSTAPD_CONF_PATH as OC_HOSTAPD_CONF_PATH
from offspot_config.constants import LATEST_CONFIG_PATH as OC_LATEST_CONFIG_PATH
from offspot_config.constants import OFFSPOT_CONFIG_PATH as OC_OFFSPOT_CONFIG_PATH

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME") or "missing"
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD") or "missing"

SESSION_COOKIE_NAME = os.getenv("SESSION_COOKIE_NAME") or "session_id"
DEFAULT_SESSION_DURATION_MN = int(os.getenv("DEFAULT_SESSION_DURATION_MN") or "60")

TEMPLATES_DIR = Path(__file__).with_name("templates")
STATIC_DIR = (
    Path(os.getenv("STATIC_DIR", "/tmp"))
    if os.getenv("STATIC_DIR")
    else Path(__file__).with_name("static")
)

# integration
BRIDGE_SOCKET = Path(os.getenv("BRIDGE_SOCKET") or OC_BRIDGE_SOCKET)
OFFSPOT_CONFIG_PATH = Path(os.getenv("OFFSPOT_CONFIG_PATH") or OC_OFFSPOT_CONFIG_PATH)
LATEST_CONFIG_PATH = Path(os.getenv("LATEST_CONFIG_PATH") or OC_LATEST_CONFIG_PATH)
DOCKER_COMPOSE_PATH = Path(os.getenv("DOCKER_COMPOSE_PATH") or OC_DOCKER_COMPOSE_PATH)
HOSTAPD_CONF_PATH = Path(os.getenv("HOSTAPD_CONF_PATH") or OC_HOSTAPD_CONF_PATH)

logging.basicConfig(level=logging.DEBUG if bool(os.getenv("DEBUG")) else logging.INFO)
logger = logging.getLogger("adminui")


class EndpointFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        return (
            record.args  # type: ignore
            and len(record.args) >= 3
            and record.args[2] != "/healthz"  # type: ignore
        )


logging.getLogger("uvicorn.access").addFilter(EndpointFilter())
