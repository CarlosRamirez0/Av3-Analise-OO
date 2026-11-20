from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


SOURCE_DIR = Path(__file__).resolve().parents[1]
GENERATOR = SOURCE_DIR / "gerar_pdfs.py"


def executar_topico(topic: str, argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=f"Gera PDFs da pasta {topic}.")
    parser.add_argument(
        "--only", action="append", default=[], metavar="ARQUIVO.pdf",
        help="Gera apenas o PDF indicado; pode ser repetido.",
    )
    args = parser.parse_args(argv)
    env = os.environ.copy()
    env["DOSSIE_TOPIC"] = topic
    if args.only:
        env["DOSSIE_ONLY"] = ",".join(args.only)
    else:
        env.pop("DOSSIE_ONLY", None)
    return subprocess.run([sys.executable, str(GENERATOR)], cwd=SOURCE_DIR.parent, env=env).returncode
