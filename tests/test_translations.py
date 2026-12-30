"""Tests for integration translation coverage."""

import json
from pathlib import Path

from custom_components.offdelay.api import FAN_SPEEDS

DOMAIN_PATH = Path(__file__).parents[1] / "custom_components" / "offdelay"


def test_select_state_translations_cover_every_option() -> None:
    """Every select option has a matching state translation."""
    translations = json.loads((DOMAIN_PATH / "translations" / "en.json").read_text(encoding="utf-8"))
    select_states = translations["entity"]["select"]["fan_speed"]["state"]

    assert set(select_states) == set(FAN_SPEEDS)
