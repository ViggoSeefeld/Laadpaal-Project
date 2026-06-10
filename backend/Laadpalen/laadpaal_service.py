
import sqlite3
from pathlib import Path

import requests

DB_DIR = Path(__file__).resolve().parents[1] / 'dtatabase'
DB_FILE = DB_DIR / 'laadpaal.db'
INIT_SQL = DB_DIR / 'init.sql'
API_BASE = 'http://localhost:5000'


def _api_get(paths):
    for path in paths:
        try:
            response = requests.get(f"{API_BASE}{path}", timeout=5)
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            continue
    return None


def _normalize_value(value):
    if isinstance(value, (dict, list)):
        return str(value)
    return value


def _sync_api_list(api_paths, table_candidates):
    data = _api_get(api_paths)
    if data is None:
        return False
    if isinstance(data, dict):
        data = [data]
    if not isinstance(data, list):
        return False

    with _get_connection() as conn:
        table = _find_table(conn, table_candidates)
        cursor = conn.execute(f"PRAGMA table_info({table})")
        table_columns = [row['name'] for row in cursor.fetchall()]
        if not table_columns:
            return False

        conn.execute(f"DELETE FROM {table}")
        if not data:
            conn.commit()
            return True

        columns = [col for col in data[0].keys() if col in table_columns]
        if not columns:
            conn.commit()
            return True

        insert_sql = f"INSERT OR REPLACE INTO {table} ({','.join(columns)}) VALUES ({','.join('?' for _ in columns)})"
        for item in data:
            values = [_normalize_value(item.get(col)) for col in columns]
            conn.execute(insert_sql, values)
        conn.commit()
    return True


def sync_requests_from_api():
    return _sync_api_list(
        ['/requests', '/auth_requests', '/pending_requests'],
        ['auth_requests', 'pending_requests', 'requests'],
    )


def sync_chargers_from_api():
    return _sync_api_list(
        ['/chargers', '/charger'],
        ['chargers', 'charger'],
    )


def sync_sessions_from_api():
    return _sync_api_list(
        ['/sessions', '/session'],
        ['sessions', 'session'],
    )


def sync_all_data():
    sync_requests_from_api()
    sync_chargers_from_api()
    sync_sessions_from_api()


def _get_connection():
    DB_DIR.mkdir(parents=True, exist_ok=True)
    initialize_db = not DB_FILE.exists() and INIT_SQL.exists()
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    if initialize_db:
        with INIT_SQL.open('r', encoding='utf-8') as init_file:
            conn.executescript(init_file.read())
            conn.commit()
    return conn



def _find_table(conn, candidates):
    cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = {row['name'] for row in cursor.fetchall()}
    for candidate in candidates:
        if candidate in tables:
            return candidate
    return candidates[0]


def _find_column(conn, table, candidates):
    cursor = conn.execute(f"PRAGMA table_info({table})")
    columns = {row['name'] for row in cursor.fetchall()}
    for candidate in candidates:
        if candidate in columns:
            return candidate
    return candidates[0]


def get_pending_requests() -> list:
    """Fetch all pending requests from the local SQL database."""
    try:
        sync_requests_from_api()
        with _get_connection() as conn:
            table = _find_table(conn, ['auth_requests', 'pending_requests', 'requests'])
            status_col = _find_column(conn, table, ['status', 'state', 'request_status'])
            rows = conn.execute(f"SELECT * FROM {table} WHERE {status_col} = ?", ('pending',)).fetchall()
            return [dict(row) for row in rows]
    except sqlite3.Error as e:
        print(f"Error fetching pending requests: {e}")
        return []


def approve_request(request_id: str) -> bool:
    """Approve a request in the local SQL database."""
    try:
        with _get_connection() as conn:
            table = _find_table(conn, ['auth_requests', 'pending_requests', 'requests'])
            id_col = _find_column(conn, table, ['id', 'request_id', 'uuid'])
            status_col = _find_column(conn, table, ['status', 'state', 'request_status'])
            cursor = conn.execute(
                f"UPDATE {table} SET {status_col} = ? WHERE {id_col} = ?",
                ('approved', request_id),
            )
            conn.commit()
            if cursor.rowcount == 0:
                print(f"No pending request found with id {request_id}")
                return False
            print(f"Request {request_id} approved successfully")
            return True
    except sqlite3.Error as e:
        print(f"Error approving request {request_id}: {e}")
        return False


def reject_request(request_id: str) -> bool:
    """Reject a pending request in the local SQL database."""
    try:
        with _get_connection() as conn:
            table = _find_table(conn, ['auth_requests', 'pending_requests', 'requests'])
            id_col = _find_column(conn, table, ['id', 'request_id', 'uuid'])
            status_col = _find_column(conn, table, ['status', 'state', 'request_status'])
            cursor = conn.execute(
                f"UPDATE {table} SET {status_col} = ? WHERE {id_col} = ?",
                ('rejected', request_id),
            )
            conn.commit()
            if cursor.rowcount == 0:
                print(f"No pending request found with id {request_id}")
                return False
            print(f"Request {request_id} rejected successfully")
            return True
    except sqlite3.Error as e:
        print(f"Error rejecting request {request_id}: {e}")
        return False


def get_all_chargers():
    try:
        sync_chargers_from_api()
        with _get_connection() as conn:
            table = _find_table(conn, ['chargers', 'charger'])
            rows = conn.execute(f"SELECT * FROM {table}").fetchall()
            return [dict(row) for row in rows]
    except sqlite3.Error as e:
        print(f"Error fetching chargers: {e}")
        return []


def get_charger_by_serial(serial):
    try:
        sync_chargers_from_api()
        with _get_connection() as conn:
            table = _find_table(conn, ['chargers', 'charger'])
            serial_col = _find_column(conn, table, ['serial', 'id'])
            row = conn.execute(
                f"SELECT * FROM {table} WHERE {serial_col} = ?",
                (serial,),
            ).fetchone()
            return dict(row) if row else None
    except sqlite3.Error as e:
        print(f"Error fetching charger {serial}: {e}")
        return None


def update_autostart(serial, autoStart):
    """Enable or disable autostart for a charger."""
    try:
        with _get_connection() as conn:
            table = _find_table(conn, ['chargers', 'charger'])
            serial_col = _find_column(conn, table, ['serial', 'id'])
            autostart_col = _find_column(conn, table, ['autostart', 'autostart_enabled', 'enabled'])
            cursor = conn.execute(
                f"UPDATE {table} SET {autostart_col} = ? WHERE {serial_col} = ?",
                (1 if autoStart else 0, serial),
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Error updating autostart for charger {serial}: {e}")
        return False


def update_led_settings(serial, led_brightness):
    """Update LED brightness for a charger."""
    try:
        with _get_connection() as conn:
            table = _find_table(conn, ['chargers', 'charger'])
            serial_col = _find_column(conn, table, ['serial', 'id'])
            brightness_col = _find_column(conn, table, ['led_brightness', 'brightness'])
            cursor = conn.execute(
                f"UPDATE {table} SET {brightness_col} = ? WHERE {serial_col} = ?",
                (led_brightness, serial),
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Error updating LED settings for charger {serial}: {e}")
        return False


def get_all_sessions():
    """Fetch all charging sessions from the local SQL database."""
    try:
        sync_sessions_from_api()
        with _get_connection() as conn:
            table = _find_table(conn, ['sessions', 'session'])
            rows = conn.execute(f"SELECT * FROM {table}").fetchall()
            return [dict(row) for row in rows]
    except sqlite3.Error as e:
        print(f"Error fetching sessions: {e}")
        return []


def get_session_by_id(session_id):
    """Fetch a single charging session by ID from the local SQL database."""
    try:
        sync_sessions_from_api()
        with _get_connection() as conn:
            table = _find_table(conn, ['sessions', 'session'])
            id_col = _find_column(conn, table, ['id', 'session_id', 'uuid'])
            row = conn.execute(
                f"SELECT * FROM {table} WHERE {id_col} = ?",
                (session_id,),
            ).fetchone()
            return dict(row) if row else None
    except sqlite3.Error as e:
        print(f"Error fetching session {session_id}: {e}")
        return None
