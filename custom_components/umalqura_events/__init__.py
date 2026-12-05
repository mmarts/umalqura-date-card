"""One HACS integration supplies the card and the existing private event engine."""
from .events import CONFIG_SCHEMA, DOMAIN, async_setup as async_setup_events
from .frontend import async_register_frontend


async def async_setup(hass, config):
    if DOMAIN not in hass.data:
        # Keep the original YAML destination names and HA Store key unchanged.
        settings = dict(config)
        settings.setdefault(DOMAIN, {})
        if not await async_setup_events(hass, settings):
            return False
    await async_register_frontend(hass)
    return True


async def async_setup_entry(hass, entry):
    # HA already ran async_setup; never create a second manager or duplicate timers.
    return DOMAIN in hass.data