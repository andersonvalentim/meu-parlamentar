#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_PYTHON="$PROJECT_DIR/.venv/bin/python"

if [[ ! -x "$VENV_PYTHON" ]]; then
  echo "Python do virtualenv nao encontrado em: $VENV_PYTHON" >&2
  echo "Crie o ambiente e instale dependencias antes de usar no Claude Desktop." >&2
  exit 1
fi

export MCP_TRANSPORT="${MCP_TRANSPORT:-stdio}"
export PYTHONPATH="$PROJECT_DIR/src${PYTHONPATH:+:$PYTHONPATH}"
cd "$PROJECT_DIR"
exec "$VENV_PYTHON" -m meu_parlamentar_mcp.server
