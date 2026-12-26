"""Optional Codex CLI check. A local stub sees the request and returns no work."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SHARED = Path(__file__).resolve().parents[1] / "shared"
BODIES = {
    file.parent.name: file.read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()
    for file in sorted(SHARED.glob("*/SKILL.md"))
}
NEXT = (SHARED / "unbounded-discovery/references/next.md").read_text(encoding="utf-8").strip()


class Stub(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        # Compare JSON-escaped strings so nesting and line breaks don't matter.
        request = json.dumps(data["input"]).replace(r"\r\n", r"\n")
        if NEXT.split(".", 1)[0] in request:
            self.server.leaked = True
        if "$unbounded-discovery" in request:
            self.server.other_names = [n for n in BODIES if n != "unbounded-discovery" and n in request]
        self.server.loaded.append([
            name for name, body in BODIES.items() if json.dumps(body)[1:-1] in request
        ])
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        self.wfile.write(
            b'data: {"type":"response.created","response":{"id":"test"}}\n\n'
            b'data: {"type":"response.completed","response":{"id":"test",'
            b'"status":"completed","output":[]}}\n\n'
        )


def check(root, server, single=False):
    home, config, work = root / "home", root / "codex", root / "workspace"
    home.mkdir()
    config.mkdir()
    work.mkdir()
    env = {k: os.environ[k] for k in ("PATH", "SystemRoot", "WINDIR", "PATHEXT") if k in os.environ}
    env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(config), TEMP=str(root),
               TMP=str(root), APPDATA=str(home), LOCALAPPDATA=str(home), PYTHONUTF8="1")
    installer = [sys.executable, SHARED.parent / "install.py"]
    if os.name == "nt":
        # Windows can resolve the real profile despite an overridden USERPROFILE.
        installer.append("--codex")
    if single:
        installer.extend(["--only", "discovery"])
    subprocess.run(installer, env=env, cwd=work, check=True)
    provider = (
        'model_providers.fixture={name="Fixture",wire_api="responses",'
        f'base_url="http://127.0.0.1:{server.server_port}/v1",'
        'requires_openai_auth=false,request_max_retries=0,stream_max_retries=0}'
    )
    command = [
        "codex", "exec", "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
        "--model", "fixture", "-c", 'model_provider="fixture"', "-c", provider,
        "-c", "project_doc_max_bytes=0",
    ]
    cases = [
        *((f"${name}", [name]) for name in BODIES),
        ("Can you brainstorm a useful project?", []),
        ("What is two plus two?", []),
        ("Explain $unbounded-open without running it.", None),
    ]
    if single:
        cases = [("$unbounded-discovery", ["unbounded-discovery"])]
    for prompt, expected in cases:
        server.loaded = []
        server.leaked = False
        server.other_names = []
        result = subprocess.run(
            command + [prompt], env=env, cwd=work, timeout=45,
            stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if result.returncode:
            raise RuntimeError(f"Codex CLI failed for {prompt!r}\n{result.stderr[-800:]}")
        print(f"{prompt!r}  loaded skills per request: {server.loaded}")
        if prompt == "$unbounded-discovery":
            print(f"Other UNBOUNDED names in input: {server.other_names}")
            if single and server.other_names:
                raise RuntimeError("Unexpected sibling context in Discovery-only test")
        if server.leaked:
            raise RuntimeError("The Discovery continuation reached the initial request")
        if not server.loaded or (expected is not None and server.loaded != [expected]):
            raise RuntimeError(f"Unexpected skill loading for {prompt!r}")


if __name__ == "__main__":
    if shutil.which("codex") is None:
        raise SystemExit("This optional check needs Codex CLI installed.")
    if len(BODIES) != 5:
        raise SystemExit("Expected five shared packages")
    with tempfile.TemporaryDirectory() as directory, HTTPServer(("127.0.0.1", 0), Stub) as stub:
        threading.Thread(target=stub.serve_forever, daemon=True).start()
        try:
            for selection in ("all", "single"):
                root = Path(directory) / selection
                root.mkdir()
                check(root, stub, single=selection == "single")
        finally:
            stub.shutdown()
