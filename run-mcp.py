#!/home/averstappen/.local/share/unifi-mcp/.venv/bin/python
"""Wrapper: load UniFi MCP credentials from the 600-mode env file, then run the stdio server."""

import os
from pathlib import Path

ENV_FILE = Path.home() / ".config/unifi-mcp/unifi-mcp.env"
if ENV_FILE.exists():
    for raw in ENV_FILE.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        os.environ[key.strip()] = value

from unifi_mcp.server import main

if __name__ == "__main__":
    main()
