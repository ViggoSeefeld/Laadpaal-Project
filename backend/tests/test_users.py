from unittest.mock import MagicMock, patch
from project.routes.users import get_users

# Cursor: A database object used to retrieve and manipulate data row by row,
# rather than fetching an entire result set at once.

# Cursor contains the most important database actions:
# execute() = Run SQL
# fetchall() = Get data
# fetchone() = Get one row



# Verify if there is result of fake user data

# patch: replace the real data with fake data
# patch the users namespace (NOT project.routes.users.get_db)
@patch("project.routes.users.get_db")
def test_get_users(mock_get_db):
    
    # STEP 1: Create fake connection
    mock_conn = MagicMock()

    # STEP 2: Create fake cursor
    # This pretends to be 'cursor' (see users.py)
    mock_cursor = MagicMock()

    # STEP 3: Tell connection to return fake cursor
    mock_conn.cursor.return_value = mock_cursor

    # STEP 4: Tell get_db() to return fake connection
    mock_get_db.return_value = mock_conn

    # STEP 5: Fake database results
    fake_users = [
        {"id": 1, "name": "John"},
        {"id": 2, "name": "Alice"}
    ]

    # STEP 6: cursor.fetchall() returns fake users
    mock_cursor.fetchall.return_value = fake_users

    # STEP 7: Call the function
    result = get_users()

    # STEP 8: Check if result is correct
    # assert' means that you check if something is true.
    # If the condition is true, then the results shows the data 
    # of the fake users and so the test continues,
    # if its false, python raises an AssertionError.
    assert result == fake_users

    # STEP 9: Check SQL Query
    # This checks if the function execute the correct SQL Query exactly 1 time
    mock_cursor.execute.assert_called_once_with(
        "SELECT * FROM users"
    )

    # STEP 10: Check connection closed
    mock_conn.close.assert_called_once()



# Verify if there is empty ([]) result when there are no users

# patch: replace the real data with fake data
# patch the users namespace (NOT project.routes.users.get_db)
@patch("project.routes.users.get_db")
def test_get_users_empty(mock_get_db):

    mock_conn = MagicMock()
    mock_cursor = MagicMock()

    mock_conn.cursor.return_value = mock_cursor
    mock_get_db.return_value = mock_conn

    # No users returned
    mock_cursor.fetchall.return_value = []

    result = get_users()

    assert result == []