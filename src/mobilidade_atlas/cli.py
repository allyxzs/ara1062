"""CLI: demo | atlas <zones.json> | grafico [path] | serve | --version."""
import json
import sys

from . import __version__
from .core import atlas, demo_input, grafico_svg, report
from .server import serve

USAGE = """ARA 1062 Urban Mobility Atlas
Usage:
  ara1062 demo
  ara1062 atlas <zones.json>
  ara1062 grafico [path]
  ara1062 serve
  ara1062 --version"""


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(USAGE, file=sys.stderr)
        return 1
    cmd = args[0]
    try:
        if cmd in ("--version", "version"):
            print(f"ara1062 {__version__}")
        elif cmd == "demo":
            print(report(atlas(demo_input())))
        elif cmd == "atlas":
            if len(args) < 2:
                print(USAGE, file=sys.stderr)
                return 1
            with open(args[1], encoding="utf-8") as f:
                print(report(atlas(json.load(f))))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(args) >= 2:
                with open(args[1], "w", encoding="utf-8", newline="\n") as f:
                    f.write(svg)
                print(f"wrote {args[1]}")
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            serve()
        else:
            print(USAGE, file=sys.stderr)
            return 1
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
