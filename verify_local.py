from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.request import urlopen


root = Path(__file__).resolve().parent
server = ThreadingHTTPServer(
    ("127.0.0.1", 0),
    partial(SimpleHTTPRequestHandler, directory=str(root)),
)
thread = Thread(target=server.serve_forever, daemon=True)
thread.start()
try:
    base = f"http://127.0.0.1:{server.server_port}/"
    results = {}
    for name in (
        "index.html",
        "targets.mind",
        "assets/ADR_23_AR.mp4",
        "poster_A3_final.png",
        "poster_A3_final.pdf",
        "assets/source/poster_A3_final_user.png",
    ):
        with urlopen(base + name, timeout=15) as response:
            results[name] = (response.status, response.headers.get("Content-Type"), len(response.read()))
    print(results)
finally:
    server.shutdown()
    server.server_close()
