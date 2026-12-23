
import subprocess
import threading
import time

def start_sshx():
    time.sleep(15)
    try:
        print("[SSHX] Starting terminal...", flush=True)

        process = subprocess.Popen(
            ["/usr/local/bin/sshx"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )

        for line in process.stdout:
            print("[SSHX]", line.rstrip(), flush=True)

        print("[SSHX] Process exited:", process.wait(), flush=True)

    except Exception as e:
        print("[SSHX ERROR]", str(e), flush=True)

threading.Thread(target=start_sshx, daemon=True).start()

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
