from unittest.mock import MagicMock, patch
from users import get_users

@patch("project.routes.users.get_db")
def test_get_users(mock_get_db):
    
    # STEP 1: Create fake connection
    mock_conn = MagicMock()