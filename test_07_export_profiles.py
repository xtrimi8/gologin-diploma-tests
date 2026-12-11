import pytest
import requests

from config import BASE_URL, TOKEN

pytestmark = pytest.mark.api


def test_export_profiles_csv() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    payload: dict[str, list[str]] = {
        "browsersIds": [
            "6afda4bbc5ff53ddaf467adb",
            "6afd8c3e1ab750da817c4cbb",
        ]
    }
    response: requests.Response = requests.post(
        f"{BASE_URL}/browser/browsers.csv",
        json=payload,
        headers=headers,
    )

    assert response.status_code == 201, f"Ожидали 201, получили {response.status_code}"
