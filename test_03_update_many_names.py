import requests
from config import BASE_URL, TOKEN


def test_update_many_profiles_names() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    payload: list[dict[str, str]] = [
        {
            "profileId": "6b0bd87af1e7532cfb4f25db",
            "name": "API_Test_Profile_14",
        },
        {
            "profileId": "6b0bd7709c7e8275bdd15f9c",
            "name": "API_Test_Profile_13",
        },
    ]
    response: requests.Response = requests.patch(
        f"{BASE_URL}/browser/name/many",
        json=payload,
        headers=headers,
    )

    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"
