import requests

API_BASE_URL = "http://127.0.0.1:8000"


def get_pairs_from_api(beginner_only: bool = False, limit: int = 10):
    url = f"{API_BASE_URL}/pairs"
    params = {
        "beginner_only": str(beginner_only).lower(),
        "limit": limit,
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    return data["items"]