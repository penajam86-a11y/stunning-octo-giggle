# ComfyUI SSHX Browser Terminal

A minimal ComfyUI custom node that starts an SSHX session when ComfyUI imports
the node. The SSHX URL should appear in the machine/container startup logs.

## Add to ComfyDeploy

Use this repository as a Custom Node Git URL:

`https://github.com/YOUR-USERNAME/comfyui-sshx-custom-node`

The repository root must contain `__init__.py`.

## Important

- This is a custom-node startup hook, not an official ComfyDeploy terminal feature.
- It only works if the machine is allowed to install/run the SSHX client and
  outbound network access is available.
- It does not bypass plan restrictions on custom nodes, machine creation, or
  networking.
- Treat the printed SSHX URL as a password: anyone with it may access the shell.
- Stop the machine to terminate the session.
