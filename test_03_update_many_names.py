import pytest
import requests

from config import BASE_URL, TOKEN

pytestmark = pytest.mark.api


def test_update_many_profiles_names() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    payload: list[dict[str, str]] = [
        {
            "profileId": "6afda4bbc5ff53ddaf467adb",
            "name": "API_Test_Profile_14",
        },
        {
            "profileId": "6afd8c3e1ab750da817c4cbb",
            "name": "API_Test_Profile_13",
        },
    ]
    response: requests.Response = requests.patch(
        f"{BASE_URL}/browser/name/many",
        json=payload,
        headers=headers,
    )

    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"
