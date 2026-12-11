from typing import Any
import requests
from config import BASE_URL, TOKEN
import pytest

pytestmark = pytest.mark.api


def test_update_many_profiles_proxies() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    payload: dict[str, Any] = {
        "profileIds": [
            "6b0bd87af1e7532cfb4f25db",
            "6b0bd7709c7e8275bdd15f9c",
        ],
        "proxy": {
            "mode": "gologin",
            "autoProxyRegion": "us",
        },
    }
    response: requests.Response = requests.patch(
        f"{BASE_URL}/browser/proxy/many/v2",
        json=payload,
        headers=headers,
    )

    assert response.status_code == 204, f"Ожидали 204, получили {response.status_code}"
