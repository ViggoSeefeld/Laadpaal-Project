import requests
from unittest.mock import patch

def get_data():
    return requests.get("https://api.example.com").json()

@patch("requests.get")
def test_get_data(mock_get):
    mock_get.return_value.json.return_value = {"name": "Alice"}

    result = get_data()

    assert result["name"] == "Alice"