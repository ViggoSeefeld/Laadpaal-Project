import requests
from Laadpaal import Laadpaal

def get_pending_requests() -> list:
    """Fetch all pending requests from localhost:5000/api/auth/pending
    Returns:
        list: A list of pending requests, or an empty list if an error occurs."""
    try:
        response = requests.get('http://localhost:5000/api/auth/pending')
        response.raise_for_status()
        return response
    except requests.exceptions.RequestException as e:
        print(f"Error fetching pending requests: {e}")
        return []

def approve_request(request_id: str) -> bool:
    """Approve a request using POST to the approval endpoint"""
    try:
        url = f'http://localhost:5000/api/auth/{request_id}/approve'
        response = requests.post(url)
        response.raise_for_status()
        print(f"Request {request_id} approved successfully")
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error approving request {request_id}: {e}")
        return False

def reject_request():
    pass

def get_all_chargers():
    pass

def get_charger_by_serial(serial):
    pass

def update_autostart(serial, autoStart):
    pass

def update_led_settings(serial, ledBrightness, ledColor):
    pass

def get_all_sessions():
    pass

def get_session_by_id(session_id):
    pass
