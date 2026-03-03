"""Camada HTTP compartilhada entre os clientes de API."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import httpx

from .config import HTTP_TIMEOUT_SECONDS, USER_AGENT


class ApiError(RuntimeError):
    """Erro de comunicacao ou resposta invalida das APIs."""


@dataclass(slots=True)
class ApiClient:
    """Cliente HTTP simples para chamadas GET com retorno JSON."""

    base_url: str
    _client: httpx.Client = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._client = httpx.Client(
            base_url=self.base_url,
            timeout=HTTP_TIMEOUT_SECONDS,
            headers={
                "Accept": "application/json",
                "User-Agent": USER_AGENT,
            },
        )

    def get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        response = self._client.get(path, params=self._clean_params(params or {}))
        if response.status_code >= 400:
            raise ApiError(
                f"Falha na requisicao GET {self.base_url}{path}: "
                f"HTTP {response.status_code} - {response.text[:300]}"
            )

        try:
            return response.json()
        except Exception as exc:  # noqa: BLE001
            raise ApiError(
                f"Resposta nao-JSON em GET {self.base_url}{path}: {response.text[:200]}"
            ) from exc

    @staticmethod
    def _clean_params(params: dict[str, Any]) -> dict[str, Any]:
        return {key: value for key, value in params.items() if value is not None}

    def close(self) -> None:
        self._client.close()
