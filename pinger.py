import http.server, socketserver, threading, time, urllib.request, os, sys

PORT = int(os.environ.get("PORT", 8080))
URL = os.environ.get("PING_URL", "")

for i, a in enumerate(sys.argv):
    if a == "--url" and i + 1 < len(sys.argv): URL = sys.argv[i + 1]
    elif a.startswith("--url="): URL = a.split("=", 1)[1]

def ping():
    while True:
        try: urllib.request.urlopen(URL, timeout=5)
        except: pass
        time.sleep(420)

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self): self.send_response(200); self.send_header("Content-type","text/html"); self.end_headers(); self.wfile.write(f"Pinger: {URL}".encode())
    def log_message(self,*a): pass

if URL:
    threading.Thread(target=ping, daemon=True).start()
    socketserver.TCPServer(("0.0.0.0", PORT), H).serve_forever()
else:
    print("Usage: python pinger.py --url https://your-app.com")
