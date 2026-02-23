import http.server
import socketserver
import webbrowser
import os
import urllib.request
import urllib.error
import socket
import json

PORT = 8020
DIRECTORY = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(DIRECTORY, 'inventory_data.json')

# Load existing data or initialize empty
def load_data():
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading data: {e}")
    return []

# Save data to file
def save_data(data):
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def handle_proxy(self, method):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length) if content_length > 0 else None

        target_url = self.headers.get('X-Target-URL')
        if not target_url:
            self.send_error(400, "Missing X-Target-URL header")
            return

        try:
            print(f"[PROXY] {method} -> {target_url}")

            # Pass through relevant headers
            req_headers = {}
            for key in ['Content-Type', 'Authorization']:
                if key in self.headers:
                    req_headers[key] = self.headers[key]

            req = urllib.request.Request(target_url, data=body, method=method, headers=req_headers)
            with urllib.request.urlopen(req, timeout=30) as response:
                self.send_response(response.status)
                # Forward specific headers
                for key, value in response.getheaders():
                    if key.lower() in ['content-type', 'content-length']:
                        self.send_header(key, value)
                self.end_headers()
                self.wfile.write(response.read())
        except urllib.error.HTTPError as e:
            print(f"[PROXY ERROR] HTTP {e.code}: {e.reason}")
            self.send_error(e.code, str(e.reason))
        except Exception as e:
            print(f"[PROXY ERROR] {str(e)}")
            self.send_error(500, str(e))

    def do_POST(self):
        if self.path.startswith("/proxy"):
            self.handle_proxy("POST")
        elif self.path == "/api/save":
            # Save inventory data to file
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length) if content_length > 0 else None
            
            try:
                data = json.loads(body) if body else []
                if save_data(data):
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({"success": True}).encode())
                else:
                    self.send_response(500)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({"error": "Failed to save"}).encode())
            except Exception as e:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode())
        else:
            super().do_POST()

    def do_GET(self):
        if self.path.startswith("/proxy"):
            self.handle_proxy("GET")
        elif self.path == "/api/load":
            # Load inventory data from file
            try:
                data = load_data()
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(data).encode())
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode())
        elif self.path == "/":
            self.path = "/index.html"
            return super().do_GET()
        else:
            return super().do_GET()

def run_server():
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("", PORT), Handler)
    
    print(f"==========================================")
    print(f"  Storage Manager - AI Assistant")
    print(f"==========================================")
    print(f"")
    print(f"  Local URL: http://localhost:{PORT}")
    print(f"  Data file: {DATA_FILE}")
    print(f"")
    print(f"  Press Ctrl+C to stop the server")
    print(f"==========================================")
    print(f"")
    
    # Auto-open browser
    webbrowser.open(f"http://localhost:{PORT}")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
        httpd.shutdown()
        httpd.server_close()
        print("Goodbye!")

if __name__ == "__main__":
    run_server()
