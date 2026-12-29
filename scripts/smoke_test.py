"""Run a local end-to-end smoke test against both development servers."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]


def wait_for(url, process):
    for _ in range(60):
        if process.poll() is not None:
            raise RuntimeError(f"Server exited before {url} became available")
        try:
            with urlopen(url, timeout=1) as response:
                if response.status == 200:
                    return
        except (URLError, TimeoutError):
            time.sleep(0.5)
    raise RuntimeError(f"Timed out waiting for {url}")


def main():
    node = shutil.which("node")
    if not node:
        raise RuntimeError("Node.js is required")

    processes = []
    with tempfile.TemporaryFile() as logs:
        try:
            backend = subprocess.Popen(
                [
                    sys.executable,
                    "-m",
                    "uvicorn",
                    "app.main:app",
                    "--host",
                    "127.0.0.1",
                    "--port",
                    "8000",
                ],
                cwd=ROOT / "backend",
                env={**os.environ, "MOCK_MODE": "true"},
                stdout=logs,
                stderr=logs,
            )
            processes.append(backend)
            wait_for("http://127.0.0.1:8000/api/health", backend)

            frontend = subprocess.Popen(
                [
                    node,
                    "node_modules/vite/bin/vite.js",
                    "--host",
                    "127.0.0.1",
                    "--port",
                    "5173",
                    "--strictPort",
                ],
                cwd=ROOT / "frontend",
                stdout=logs,
                stderr=logs,
            )
            processes.append(frontend)
            wait_for("http://127.0.0.1:5173", frontend)

            payload = json.dumps(
                {
                    "messages": [{"role": "user", "content": "What is an API?"}],
                    "tone": "sad",
                }
            ).encode()
            request = Request(
                "http://127.0.0.1:5173/api/chat",
                data=payload,
                headers={"Content-Type": "application/json"},
            )
            with urlopen(request, timeout=15) as response:
                stream = response.read().decode()
                assert response.headers.get_content_type() == "text/event-stream"
                assert "data: [DONE]" in stream
                chunks = [
                    json.loads(line[6:])["text"]
                    for line in stream.splitlines()
                    if line.startswith("data: {")
                ]
                assert "one step at a time" in "".join(chunks)
            print("Both servers started and the proxied Sad / Upset stream completed.")
        except Exception:
            logs.seek(0)
            print(logs.read().decode(errors="replace"), file=sys.stderr)
            raise
        finally:
            for process in reversed(processes):
                if process.poll() is None:
                    process.terminate()
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        process.wait()


if __name__ == "__main__":
    main()
