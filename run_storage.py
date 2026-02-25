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

def load_data():
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading data: {e}")
    return []

def save_data(data):
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    allow_reuse_address = True

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def handle_proxy(self, method):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length) if content_length > 0 else None
        
        print(f"[PROXY] {method} request with body size: {content_length} bytes")

        target_url = self.headers.get('X-Target-URL')
        if not target_url:
            self.send_error(400, "Missing X-Target-URL header")
            return

        try:
            print(f"[PROXY] {method} -> {target_url}")

            # Increase timeout now that server is threaded
            # 300s for chat/completions, 20s for status/tags
            is_status = "tags" in target_url or "models" in target_url
            timeout = 20 if is_status else 300
            print(f"[PROXY] Using timeout: {timeout}s")
            
            req_headers = {'Content-Type': 'application/json'}
            req = urllib.request.Request(target_url, data=body, method=method, headers=req_headers)
            
            with urllib.request.urlopen(req, timeout=timeout) as response:
                status = response.status
                content = response.read()
                
                self.send_response(status)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(content)
                print(f"[PROXY SUCCESS] {method} -> {target_url} ({status})")
        except urllib.error.HTTPError as e:
            print(f"[PROXY HTTP ERROR] {method} -> {target_url} : {e.code} {e.reason}")
            self.send_response(e.code)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": f"AI Server Error: {e.reason}", "code": e.code}).encode())
        except Exception as e:
            print(f"[PROXY EXCEPTION] {method} -> {target_url} : {str(e)}")
            self.send_error(500, str(e))

    def do_POST(self):
        if self.path.startswith("/proxy"):
            self.handle_proxy("POST")
        elif self.path == "/api/save":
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
    port = PORT
    max_attempts = 10
    httpd = None
    
    socketserver.TCPServer.allow_reuse_address = True
    
    for attempt in range(max_attempts):
        try:
            httpd = ThreadedTCPServer(("", port), Handler)
            break
        except OSError as e:
            if e.errno == 10048: # Port already in use
                print(f"[!] Port {port} is busy. Trying {port + 1}...")
                port += 1
            else:
                raise e
    
    if not httpd:
        print(f"[ERROR] Could not find a free port after {max_attempts} attempts.")
        return

    print(f"==========================================")
    print(f"  Storage Manager - AI Assistant")
    print(f"==========================================")
    print(f"  Local URL: http://localhost:{port}")
    print(f"  Data file: {DATA_FILE}")
    print(f"  Press Ctrl+C to stop")
    print(f"==========================================")
    
    # Only open browser if it's the standard port or manual start
    webbrowser.open(f"http://localhost:{port}")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.shutdown()

if __name__ == "__main__":
    run_server()
