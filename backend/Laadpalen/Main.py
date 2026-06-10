import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

from Laadpalen_Init import run_init
from Updates import run_updates

FRONTEND_ACCESS_TIMEOUT = 30
latest_access = time.time()

class FrontendAccessHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global latest_access
        latest_access = time.time()
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(b'OK')

    def log_message(self, format, *args):
        return


def start_access_server(port=8000):
    server = HTTPServer(('0.0.0.0', port), FrontendAccessHandler)
    server.serve_forever()

if __name__ == "__main__":
    # Run initialization once
    #run_init()

    # Start a lightweight endpoint to track frontend access.
    access_server_thread = Thread(target=start_access_server, daemon=True)
    access_server_thread.start()

    # Run updates while the frontend is being accessed.
    while time.time() - latest_access < FRONTEND_ACCESS_TIMEOUT:
        run_updates()
        print("Laadpalen data updated.")
        time.sleep(1)  # Small delay to prevent excessive CPU usage

