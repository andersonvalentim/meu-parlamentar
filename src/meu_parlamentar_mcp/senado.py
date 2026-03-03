"""Funcoes de acesso aos dados do Senado Federal."""

from __future__ import annotations

from typing import Any

import httpx

from .config import SENADO_BASE_URL, SENADO_OPENAPI_URL
from .http import ApiClient, ApiError


class SenadoService:
    """Servico com consultas frequentes da API de Dados Abertos do Senado."""

    def __init__(self) -> None:
        self.client = ApiClient(SENADO_BASE_URL)

    def listar_senadores_em_exercicio(self) -> dict[str, Any]:
        return self.client.get("/senador/lista/atual.json")

    def buscar_senador_por_nome(self, nome: str) -> dict[str, Any]:
        data = self.listar_senadores_em_exercicio()

        parlamentares = (
            data.get("ListaParlamentarEmExercicio", {})
            .get("Parlamentares", {})
            .get("Parlamentar", [])
        )

        if isinstance(parlamentares, dict):
            parlamentares = [parlamentares]

        nome_normalizado = nome.strip().lower()
        encontrados: list[dict[str, Any]] = []

        for item in parlamentares:
            identificacao = item.get("IdentificacaoParlamentar", {})
            nome_parlamentar = str(identificacao.get("NomeParlamentar", "")).lower()
            nome_completo = str(identificacao.get("NomeCompletoParlamentar", "")).lower()
            if nome_normalizado in nome_parlamentar or nome_normalizado in nome_completo:
                encontrados.append(item)

        return {
            "criterio": nome,
            "totalEncontrado": len(encontrados),
            "dados": encontrados,
        }

    def obter_senador(self, codigo: int) -> dict[str, Any]:
        return self.client.get(f"/senador/{codigo}.json")

    def obter_votacoes_senador(
        self,
        codigo: int,
        ano: int | None = None,
        mes: int | None = None,
        pagina: int | None = None,
    ) -> dict[str, Any]:
        return self.client.get(
            f"/senador/{codigo}/votacoes.json",
            params={
                "ano": ano,
                "mes": mes,
                "pagina": pagina,
            },
        )

    def obter_autorias_senador(
        self,
        codigo: int,
        ano: int | None = None,
        pagina: int | None = None,
    ) -> dict[str, Any]:
        return self.client.get(
            f"/senador/{codigo}/autorias.json",
            params={
                "ano": ano,
                "pagina": pagina,
            },
        )

    def obter_mandatos_senador(self, codigo: int) -> dict[str, Any]:
        return self.client.get(f"/senador/{codigo}/mandatos.json")

    def pesquisar_materia(
        self,
        sigla: str | None = None,
        numero: int | None = None,
        ano: int | None = None,
        nome_autor: str | None = None,
        pagina: int | None = None,
    ) -> dict[str, Any]:
        return self.client.get(
            "/materia/pesquisa/lista.json",
            params={
                "sigla": sigla,
                "numero": numero,
                "ano": ano,
                "nomeAutor": nome_autor,
                "pagina": pagina,
            },
        )

    def listar_operacoes_openapi(self, filtro: str | None = None) -> dict[str, Any]:
        try:
            response = httpx.get(SENADO_OPENAPI_URL, timeout=30.0)
            response.raise_for_status()
            spec = response.json()
        except Exception as exc:  # noqa: BLE001
            raise ApiError(f"Falha ao obter OpenAPI do Senado: {exc}") from exc

        paths = spec.get("paths", {})
        filtro_l = filtro.lower() if filtro else None
        operacoes: list[dict[str, Any]] = []

        for path, methods in paths.items():
            for method, operation in methods.items():
                entry = {
                    "path": path,
                    "method": method.upper(),
                    "summary": operation.get("summary"),
                    "operationId": operation.get("operationId"),
                    "tags": operation.get("tags", []),
                }
                if not filtro_l or self._match_filter(entry, filtro_l):
                    operacoes.append(entry)

        return {
            "openapi": spec.get("openapi"),
            "title": spec.get("info", {}).get("title"),
            "totalOperacoes": len(operacoes),
            "dados": operacoes,
        }

    def consulta_generica_v3(
        self,
        path: str,
        query_params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        normalized = path if path.startswith("/") else f"/{path}"
        if not normalized.startswith("/dadosabertos/"):
            normalized = f"/dadosabertos{normalized}"

        return self.client.get(normalized, params=query_params or {})

    @staticmethod
    def _match_filter(entry: dict[str, Any], filtro: str) -> bool:
        corpus = " ".join(
            [
                str(entry.get("path", "")).lower(),
                str(entry.get("summary", "")).lower(),
                str(entry.get("operationId", "")).lower(),
                " ".join(str(tag).lower() for tag in entry.get("tags", [])),
            ]
        )
        return filtro in corpus
