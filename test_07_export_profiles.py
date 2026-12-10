import requests
from config import BASE_URL, TOKEN


def test_export_profiles_csv() -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {TOKEN}"}
    payload: dict[str, list[str]] = {
        "browsersIds": [
            "6b0bd87af1e7532cfb4f25db",
            "6b0bd7709c7e8275bdd15f9c",
        ]
    }
    response: requests.Response = requests.post(
        f"{BASE_URL}/browser/browsers.csv",
        json=payload,
        headers=headers,
    )

    assert response.status_code == 201, f"Ожидали 201, получили {response.status_code}"
