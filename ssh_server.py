"""
ssh_server.py — serves the Textual portfolio app over SSH locally.

Run:
    python ssh_server.py

Then in another terminal:
    ssh localhost -p 2222
"""

import asyncio
import asyncssh
import os
import sys
from pathlib import Path

HOST_KEY_PATH = Path(__file__).parent / "host_key"


async def generate_host_key():
    if not HOST_KEY_PATH.exists():
        print("Generating host key...")
        key = asyncssh.generate_private_key("ssh-rsa")
        key.write_private_key(str(HOST_KEY_PATH))
        HOST_KEY_PATH.chmod(0o600)
        print(f"Host key saved to {HOST_KEY_PATH}")


class PortfolioSSHServer(asyncssh.SSHServer):
    def connection_made(self, conn):
        peer = conn.get_extra_info("peername")
        print(f"[+] Connection from {peer}")

    def connection_lost(self, exc):
        if exc:
            print(f"[-] Connection error: {exc}")
        else:
            print("[-] Connection closed")

    def begin_auth(self, username):
        return False

    def password_auth_supported(self):
        return False

    def public_key_auth_supported(self):
        return False


async def handle_session(process):
    """Spawn portfolio.py piping stdin/stdout through the SSH channel."""

    # Terminal size
    width, height = 80, 24
    try:
        w, h, _, _ = process.get_terminal_size()
        if w and h:
            width, height = w, h
    except Exception:
        pass

    env = {
        **os.environ,
        "TERM": "xterm-256color",
        "COLORTERM": "truecolor",
        "COLUMNS": str(width),
        "LINES": str(height),
        "TEXTUAL_DRIVER": "linux",
    }

    portfolio_path = Path(__file__).parent / "app" / "portfolio.py"

    proc = await asyncio.create_subprocess_exec(
        sys.executable, str(portfolio_path),
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
        env=env,
    )

    async def ssh_to_proc():
        try:
            async for chunk in process.stdin:
                try:
                    proc.stdin.write(chunk)
                    await proc.stdin.drain()
                except Exception:
                    break
        except Exception:
            pass
        finally:
            try:
                proc.stdin.close()
            except Exception:
                pass

    async def proc_to_ssh():
        try:
            while True:
                data = await proc.stdout.read(4096)
                if not data:
                    break
                process.stdout.write(data)
        except Exception:
            pass

    await asyncio.gather(ssh_to_proc(), proc_to_ssh())
    await proc.wait()
    process.exit(0)


async def start_server(host="127.0.0.1", port=2222):
    await generate_host_key()

    await asyncssh.create_server(
        PortfolioSSHServer,
        host,
        port,
        server_host_keys=[str(HOST_KEY_PATH)],
        process_factory=handle_session,
        encoding=None,
    )

    print(f"\n✓ SSH portfolio running on {host}:{port}")
    print(f"  Connect with:  ssh localhost -p {port}\n")
    print("  Press Ctrl+C to stop.\n")
    await asyncio.get_event_loop().create_future()


if __name__ == "__main__":
    try:
        asyncio.run(start_server())
    except KeyboardInterrupt:
        print("\nServer stopped.")