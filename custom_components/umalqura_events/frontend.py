"""Expose only bundled public assets; appointment data stays in authenticated WS."""
import hashlib
import json
import logging
import shutil
from pathlib import Path

VERSION = "1.0.1"
READY_KEY = "umalqura_bundled_frontend"
# The card lives in the classic community folder so its owner can inspect or
# replace the file there; the bundle inside this package is only the source.
CARD_SUBDIR = ("www", "community", "umalqura-date-card")
# Served straight from the www copy: Home Assistant only serves /local/ when
# www existed at startup, which is not true on a first install.
CARD_URL = "/umalqura_card"
MARKER = ".umalqura-bundled.json"

_LOGGER = logging.getLogger(__name__)


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sync_assets(source: Path, target: Path) -> tuple[list[str], list[str]]:
    """Copy bundled card files into www, leaving files the owner edited alone."""
    marker = target / MARKER
    try:
        installed = json.loads(marker.read_text())
    except (OSError, ValueError):
        installed = {}
    if not isinstance(installed, dict):
        installed = {}
    copied, edited = [], []
    for item in sorted(source.rglob("*")):
        if not item.is_file():
            continue
        relative = item.relative_to(source).as_posix()
        destination = target / relative
        bundled = _digest(item)
        if destination.is_file():
            current = _digest(destination)
            if current != bundled and current != installed.get(relative):
                edited.append(relative)
                continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, destination)
        installed[relative] = bundled
        copied.append(relative)
    target.mkdir(parents=True, exist_ok=True)
    marker.write_text(json.dumps(installed, indent=2) + "\n")
    return copied, edited


async def async_register_frontend(hass):
    """Install the bundled card into www/community and load it from there."""
    if hass.data.get(READY_KEY):
        return
    from homeassistant.components import frontend

    source = Path(__file__).parent / "frontend"
    target = Path(hass.config.path(*CARD_SUBDIR))
    try:
        copied, edited = await hass.async_add_executor_job(sync_assets, source, target)
        if copied:
            _LOGGER.info(
                "Installed the UmmAlQura card in %s: %s", target, ", ".join(copied)
            )
        if edited:
            _LOGGER.warning(
                "Kept your own card files in %s: %s. Delete them to restore the"
                " bundled copies",
                target,
                ", ".join(edited),
            )
    except OSError as err:
        _LOGGER.warning("Could not copy the UmmAlQura card into %s: %s", target, err)
    from homeassistant.components.http import StaticPathConfig

    await hass.http.async_register_static_paths(
        [StaticPathConfig(CARD_URL, str(target), False)]
    )
    frontend.add_extra_js_url(hass, f"{CARD_URL}/loader.js?v={VERSION}")
    hass.data[READY_KEY] = True
