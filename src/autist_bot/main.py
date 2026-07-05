"""CLI entry point: autist-bot"""

from __future__ import annotations

import argparse
import webbrowser

import uvicorn

from autist_bot.server import create_app


def main() -> None:
    parser = argparse.ArgumentParser(description="Autist Bot — protocol English chat")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8787)
    parser.add_argument("--no-open", action="store_true", help="Don't open browser")
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Auto-reload when code changes (dev)",
    )
    args = parser.parse_args()

    url = f"http://{args.host}:{args.port}"
    print(f"Autist Bot starting at {url}")
    if args.reload:
        print("Reload mode ON — code changes apply automatically.")
    print("Press Ctrl+C to stop.")

    if not args.no_open:
        webbrowser.open(url)

    if args.reload:
        uvicorn.run(
            "autist_bot.server:create_app",
            factory=True,
            host=args.host,
            port=args.port,
            log_level="info",
            reload=True,
        )
    else:
        uvicorn.run(create_app(), host=args.host, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
