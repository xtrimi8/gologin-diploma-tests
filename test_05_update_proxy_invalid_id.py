from typing import Any
import requests
from config import BASE_URL, TOKEN
import pytest

pytestmark = pytest.mark.api


def test_update_proxy_with_invalid_id() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    payload: dict[str, Any] = {
        "mode": "http",
        "id": "6b083965a8fef97d3e9e7fb8",
        "host": "https://floppydata.com",
        "port": 10080,
        "username": "test_user",
        "password": "test_password",
        "customName": "France_Diploma_Test",
        "notes": "Updated via API autotest",
    }
    response: requests.Response = requests.put(
        f"{BASE_URL}/proxy/{{id}}",
        json=payload,
        headers=headers,
    )

    assert response.status_code == 403, f"Ожидали 403, получили {response.status_code}"
