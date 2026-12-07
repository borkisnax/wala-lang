#!/usr/bin/env python3
"""Soft Spot (keshi) - CRT lyric-code visualizer launcher. Standard library only.

    python run.py            # serve on localhost and open the browser
    python run.py --port 9000 --no-browser
    python run.py --t 12     # jump straight to 12s (skips boot animation)

Then click (or press any key) at the "$ node soft_spot.js" prompt to start with sound.
Keys: Space pause, Left/Right seek 5s, R restart, F fullscreen.
"""
import argparse, functools, http.server, os, socketserver, threading, webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".mp3": "audio/mpeg", ".js": "text/javascript"}

    def log_message(self, *a):  # keep the console quiet
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        # let the browser seek in audio: answer Range requests
        rng = self.headers.get("Range")
        path = self.translate_path(self.path.split("?")[0])
        if rng and rng.startswith("bytes=") and os.path.isfile(path):
            size = os.path.getsize(path)
            a, _, b = rng[6:].partition("-")
            start = int(a) if a else 0
            end = min(int(b), size - 1) if b else size - 1
            self.send_response(206)
            self.send_header("Content-Type", self.guess_type(path))
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
            self.send_header("Content-Length", str(end - start + 1))
            self.end_headers()
            with open(path, "rb") as f:
                f.seek(start)
                try:
                    self.wfile.write(f.read(end - start + 1))
                except (BrokenPipeError, ConnectionResetError):
                    pass
            return
        super().do_GET()


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--t", type=float, help="start at this many seconds")
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    if not os.path.isfile(os.path.join(ROOT, "songs", "softspot", "audio.mp3")):
        print("note: songs/softspot/audio.mp3 missing - it will run silently on its internal clock")
    url = f"http://localhost:{args.port}/songs/softspot/" + (f"?t={args.t}" if args.t is not None else "")
    with Server(("127.0.0.1", args.port), functools.partial(Handler, directory=ROOT)) as srv:
        print(f"soft_spot running at {url}   (Ctrl+C to quit)")
        if not args.no_browser:
            threading.Timer(0.6, webbrowser.open, args=(url,)).start()
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nbye")


if __name__ == "__main__":
    main()
