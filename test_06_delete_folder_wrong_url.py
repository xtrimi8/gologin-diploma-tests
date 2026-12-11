import requests
from config import BASE_URL, TOKEN
import pytest

pytestmark = pytest.mark.api


def test_delete_folder_wrong_url() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    params: dict[str, str] = {"name": "ТЕСТОВАЯ ПАПКА"}
    response: requests.Response = requests.delete(
        f"{BASE_URL}/folders/folders",
        params=params,
        headers=headers,
    )

    assert response.status_code == 404, f"Ожидали 404, получили {response.status_code}"
