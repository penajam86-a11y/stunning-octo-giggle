
import subprocess
import threading
import time

def start_sshx():
    time.sleep(15)
    try:
        print("[SSHX] Starting terminal...", flush=True)
        subprocess.Popen(
            ["/usr/local/bin/sshx"],
            stdout=None,
            stderr=None
        )
    except Exception as e:
        print("[SSHX ERROR]", str(e), flush=True)

threading.Thread(target=start_sshx, daemon=True).start()

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
