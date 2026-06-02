import json
from pathlib import Path
from unittest.mock import patch, mock_open, MagicMock

#import pytest
#import requests

from laadpaal_service import (
    fetch_laadpalen,
    load_laadpalen_from_database,
    merge_laadpalen,
    save_laadpalen_to_database,
    _record_key
)
from Laadpaal import Laadpaal


# ---------------------------------------------------
# Test _record_key
# ---------------------------------------------------

def test_record_key_with_id():
    record = {"id": 1, "serial": "ABC123"}
    assert _record_key(record) == "id:1"


def test_record_key_with_serial():
    record = {"serial": "ABC123"}
    assert _record_key(record) == "serial:ABC123"


def test_record_key_without_id_or_serial():
    record = {"name": "charger"}
    result = _record_key(record)

    assert isinstance(result, str)
    assert "charger" in result


# ---------------------------------------------------
# Test fetch_laadpalen
# ---------------------------------------------------

@patch("laadpaal_service.requests.get")
@patch("laadpaal_service.Laadpaal.from_dict")
def test_fetch_laadpalen_success(mock_from_dict, mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = [
        {"id": 1, "serial": "ABC123"}
    ]
    mock_response.raise_for_status.return_value = None

    mock_get.return_value = mock_response

    mock_laadpaal = MagicMock()
    mock_from_dict.return_value = mock_laadpaal

    result = fetch_laadpalen()

    assert len(result) == 1
    assert result[0] == mock_laadpaal

    mock_get.assert_called_once_with(
        "http://localhost:5000/api/chargers"
    )


@patch("laadpaal_service.requests.get")
def test_fetch_laadpalen_request_exception(mock_get):
    mock_get.side_effect = requests.exceptions.RequestException(
        "Connection error"
    )

    result = fetch_laadpalen()

    assert result == []


# ---------------------------------------------------
# Test load_laadpalen_from_database
# ---------------------------------------------------

@patch("pathlib.Path.exists")
def test_load_laadpalen_file_not_exists(mock_exists):
    mock_exists.return_value = False

    result = load_laadpalen_from_database()

    assert result == []


@patch("pathlib.Path.open", new_callable=mock_open,
       read_data='[{"id": 1, "serial": "ABC123"}]')
@patch("pathlib.Path.exists")
@patch("laadpaal_service.Laadpaal.from_dict")
def test_load_laadpalen_success(
    mock_from_dict,
    mock_exists,
    mock_file
):
    mock_exists.return_value = True

    mock_laadpaal = MagicMock()
    mock_from_dict.return_value = mock_laadpaal

    result = load_laadpalen_from_database()

    assert len(result) == 1
    assert result[0] == mock_laadpaal


@patch("pathlib.Path.open", side_effect=json.JSONDecodeError(
    "msg", "doc", 0))
@patch("pathlib.Path.exists")
def test_load_laadpalen_invalid_json(
    mock_exists,
    mock_open_file
):
    mock_exists.return_value = True

    result = load_laadpalen_from_database()

    assert result == []


# ---------------------------------------------------
# Test merge_laadpalen
# ---------------------------------------------------

def test_merge_laadpalen_removes_duplicates():
    paal1 = MagicMock()
    paal1.to_dict.return_value = {
        "id": 1,
        "serial": "ABC123"
    }

    paal2 = MagicMock()
    paal2.to_dict.return_value = {
        "id": 1,
        "serial": "ABC123"
    }

    result = merge_laadpalen([paal1], [paal2])

    assert len(result) == 1


def test_merge_laadpalen_adds_unique_items():
    paal1 = MagicMock()
    paal1.to_dict.return_value = {
        "id": 1,
        "serial": "ABC123"
    }

    paal2 = MagicMock()
    paal2.to_dict.return_value = {
        "id": 2,
        "serial": "XYZ999"
    }

    result = merge_laadpalen([paal1], [paal2])

    assert len(result) == 2


# ---------------------------------------------------
# Test save_laadpalen_to_database
# ---------------------------------------------------

@patch("pathlib.Path.mkdir")
@patch("pathlib.Path.open", new_callable=mock_open)
@patch("json.dump")
def test_save_laadpalen_to_database(
    mock_json_dump,
    mock_file,
    mock_mkdir
):
    paal = MagicMock()
    paal.to_dict.return_value = {
        "id": 1,
        "serial": "ABC123"
    }

    save_laadpalen_to_database([paal])

    mock_mkdir.assert_called_once_with(
        parents=True,
        exist_ok=True
    )

    mock_json_dump.assert_called_once()
    
