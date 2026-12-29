"""Tests for the shared device info."""

from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.cargus.const import DOMAIN
from custom_components.cargus.device import build_device_info


def test_account_details_stay_out_of_the_device_name():
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Cargus (user@example.com)",
        data={"source": "account", "email": "user@example.com"},
    )
    assert build_device_info(entry)["name"] == "Cargus account"
