\
import os
import subprocess
import threading

# Start SSHX once when ComfyUI imports this custom node.
# The SSHX session URL is printed to the ComfyUI process logs.
_lock = threading.Lock()
_process = None

def _start_sshx():
    global _process
    with _lock:
        if _process is not None and _process.poll() is None:
            return

        command = "curl -sSf https://sshx.io/get | sh -s run"
        env = os.environ.copy()
        env.setdefault("SHELL", "/bin/bash")

        print("[ComfyUI-SSHX] Starting browser terminal...", flush=True)
        try:
            _process = subprocess.Popen(
                ["/bin/bash", "-lc", command],
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=None,
                stderr=None,
                start_new_session=True,
            )
            print(
                f"[ComfyUI-SSHX] Launcher started (PID {_process.pid}). "
                "Find the SSHX URL in the following startup logs.",
                flush=True,
            )
        except Exception as exc:
            print(f"[ComfyUI-SSHX] Failed to start SSHX: {exc}", flush=True)

_start_sshx()

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
