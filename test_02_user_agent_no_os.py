import requests
from config import BASE_URL, TOKEN
import pytest

pytestmark = pytest.mark.api


def test_get_latest_user_agent_without_os() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    response: requests.Response = requests.get(
        f"{BASE_URL}/browser/latest-useragent",
        headers=headers,
    )

    assert response.status_code == 400, f"Ожидали 400, получили {response.status_code}"
    data: dict = response.json()
    assert data.get("error") == "Bad Request"
    assert data["message"][0]["property"] == "os"
