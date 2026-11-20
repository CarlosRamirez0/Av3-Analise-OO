from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


SOURCE_DIR = Path(__file__).resolve().parent
GENERATORS_DIR = SOURCE_DIR / "geradores"
TOPIC_SCRIPTS = {
    "01-Proposta": "gerar_proposta.py",
    "02-Visao-e-requisitos": "gerar_visao_requisitos.py",
    "03-Diagramas": "gerar_diagramas.py",
    "04-Persistencia": "gerar_persistencia.py",
    "05-Qualidade-e-processo": "gerar_qualidade.py",
    "06-Entrega": "gerar_entrega.py",
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Gera os PDFs por pasta temática e recompila o dossiê."
    )
    parser.add_argument("--topic", choices=TOPIC_SCRIPTS, help="Gera somente esta pasta temática.")
    parser.add_argument("--only", action="append", default=[], metavar="ARQUIVO.pdf",
                        help="Gera somente os PDFs indicados; usado com --topic.")
    args = parser.parse_args()

    topics = [args.topic] if args.topic else list(TOPIC_SCRIPTS)
    for topic in topics:
        command = [sys.executable, str(GENERATORS_DIR / TOPIC_SCRIPTS[topic])]
        for filename in args.only:
            command.extend(["--only", filename])
        result = subprocess.run(command, cwd=SOURCE_DIR.parent)
        if result.returncode:
            return result.returncode

    # A execução parcial atualiza apenas os PDFs do tópico selecionado.
    # A execução geral também compila o arquivo completo.
    if not args.topic:
        return subprocess.run([sys.executable, str(SOURCE_DIR / "montar_dossie.py")],
                              cwd=SOURCE_DIR.parent).returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
