from __future__ import annotations
import argparse
import json
from pathlib import Path
from .core import analyze

def main() -> None:
    parser = argparse.ArgumentParser(description="ZeroTrustMetrics")
    parser.add_argument("input", nargs="?", help="Archivo JSON de entrada")
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text()) if args.input else {}
    print(json.dumps(analyze(data), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
