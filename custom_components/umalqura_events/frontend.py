"""Expose only bundled public assets; appointment data stays in authenticated WS."""
from pathlib import Path

ASSET_URL = "/umalqura_static"
VERSION = "1.1.1"
READY_KEY = "umalqura_bundled_frontend"


async def async_register_frontend(hass):
    """Register once for both YAML and config-entry setup, without editing www."""
    if hass.data.get(READY_KEY):
        return
    from homeassistant.components import frontend
    from homeassistant.components.http import StaticPathConfig

    await hass.http.async_register_static_paths([
        StaticPathConfig(ASSET_URL, str(Path(__file__).parent / "frontend"), False)
    ])
    frontend.add_extra_js_url(hass, f"{ASSET_URL}/loader.js?v={VERSION}")
    hass.data[READY_KEY] = True