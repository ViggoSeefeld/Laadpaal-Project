from unittest.mock import MagicMock, patch
from users import get_users

@patch("project.routes.users.get_db")
def test_get_users(mock_get_db):

    # Fake users from database
    fake_users = [
        {"id": 1, "name": "John"},
        {"id": 2, "name": "Emma"}
    ]

    # Create fake connection and cursor
    mock_conn = MagicMock()
    mock_cursor = MagicMock()

    # Configure mocks
    mock_get_db.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.fetchall.return_value = fake_users

    # Run function
    result = get_users()

    # Check returned data
    assert result == fake_users

    # Check important calls
    mock_conn.cursor.assert_called_once_with(dictionary=True)
    mock_cursor.execute.assert_called_once_with("SELECT * FROM users")
    mock_cursor.fetchall.assert_called_once()
    mock_conn.close.assert_called_once()