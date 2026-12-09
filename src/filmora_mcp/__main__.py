"""Entry point for ``python -m filmora_mcp``.

The MCP server is not implemented yet; see the Status section in README.md.
"""

import sys

from filmora_mcp import __version__


def main() -> int:
    print(
        f"filmora-mcp {__version__}: the MCP server is not implemented yet. "
        "See https://github.com/devrishal-organisation/filmora-mcp for progress.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
