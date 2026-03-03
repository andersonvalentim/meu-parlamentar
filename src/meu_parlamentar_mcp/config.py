"""Configuracoes do MCP meu-parlamentar."""

from __future__ import annotations

import os

CAMARA_BASE_URL = os.getenv("CAMARA_BASE_URL", "https://dadosabertos.camara.leg.br/api/v2")
SENADO_BASE_URL = os.getenv("SENADO_BASE_URL", "https://legis.senado.leg.br/dadosabertos")
SENADO_OPENAPI_URL = os.getenv(
    "SENADO_OPENAPI_URL",
    "https://legis.senado.leg.br/dadosabertos/v3/api-docs",
)
HTTP_TIMEOUT_SECONDS = float(os.getenv("MEU_PARLAMENTAR_TIMEOUT_SECONDS", "30"))
USER_AGENT = os.getenv(
    "MEU_PARLAMENTAR_USER_AGENT",
    "meu-parlamentar-mcp/0.1.0 (+public-data-client)",
)
