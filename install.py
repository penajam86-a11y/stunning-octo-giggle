#!/usr/bin/env python3
"""Install SSHX during the ComfyDeploy image build."""

import os
import subprocess
import sys


def main() -> None:
    env = os.environ.copy()
    env.setdefault("HOME", "/root")
    env["PATH"] = f"{env['HOME']}/.local/bin:/usr/local/bin:/usr/bin:/bin:" + env.get("PATH", "")

    print("[SSHX] Installing SSHX...", flush=True)
    result = subprocess.run(
        ["bash", "-lc", "curl -fsSL https://sshx.io/get | sh"],
        env=env,
        text=True,
        check=False,
    )

    if result.returncode != 0:
        raise SystemExit(f"[SSHX] Installer failed with exit code {result.returncode}")

    print("[SSHX] Installation step finished.", flush=True)


if __name__ == "__main__":
    main()
