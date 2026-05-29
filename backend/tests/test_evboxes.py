from unittest.mock import MagicMock, patch
from project.routes.evboxes import get_evboxes

# Verify EV boxes are returned correctly
@patch("project.routes.evboxes.get_db")
def test_get_evboxes(mock_get_db):

    # STEP 1: Create fake connection
    mock_conn = MagicMock()

    # STEP 2: Create fake cursor
    mock_cursor = MagicMock()

    # STEP 3: conn.cursor() returns fake cursor
    mock_conn.cursor.return_value = mock_cursor

    # STEP 4: get_db() returns fake connection
    mock_get_db.return_value = mock_conn

    # STEP 5: Fake EV box data
    fake_evboxes = [
        {
            "EVBOXID": 1,
            "locationName": "Amsterdam Station",
            "status": "Available",
            "sessionEnd": None
        },
        {
            "EVBOXID": 2,
            "locationName": "Rotterdam Center",
            "status": "Charging",
            "sessionEnd": "2026-05-29 15:30:00"
        }
    ]

    # STEP 6: fetchall() returns fake data
    mock_cursor.fetchall.return_value = fake_evboxes

    # STEP 7: Call the function
    result = get_evboxes()

    # STEP 8: Verify returned result
    assert result == fake_evboxes



# Verify the SQL query gets executed
@patch("project.routes.evboxes.get_db")
def test_get_evboxes_executes_query(mock_get_db):

    # Create fake connection
    mock_conn = MagicMock()

    # Create fake cursor
    mock_cursor = MagicMock()

    # Tell connection to return fake cursor
    mock_conn.cursor.return_value = mock_cursor

    # Tell get_db() to return fake connection
    mock_get_db.return_value = mock_conn

    # Prevent None issues
    mock_cursor.fetchall.return_value = []

    # Call function
    get_evboxes()

    # Get the actual SQL query passed into execute()
    executed_query = mock_cursor.execute.call_args[0][0]

    # Verify important SQL parts exist
    assert "FROM evboxes" in executed_query
    assert "LEFT JOIN chargeSessions" in executed_query
    assert "LEFT JOIN EVBOXLocations" in executed_query