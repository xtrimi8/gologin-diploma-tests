import requests
from config import BASE_URL, TOKEN
import pytest

pytestmark = pytest.mark.api


def test_get_latest_user_agent_win() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    params: dict[str, str] = {"os": "win"}
    response: requests.Response = requests.get(
        f"{BASE_URL}/browser/latest-useragent",
        headers=headers,
        params=params,
    )

    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"
    assert "Windows" in response.text, "В ответе не найдена информация о Windows User-Agent"
