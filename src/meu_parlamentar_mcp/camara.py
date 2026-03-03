"""Funcoes de acesso aos dados da Camara dos Deputados."""

from __future__ import annotations

from typing import Any

from .config import CAMARA_BASE_URL
from .http import ApiClient


class CamaraService:
    """Servico com consultas frequentes da API da Camara."""

    def __init__(self) -> None:
        self.client = ApiClient(CAMARA_BASE_URL)

    def buscar_deputados(
        self,
        nome: str | None = None,
        sigla_uf: str | None = None,
        sigla_partido: str | None = None,
        legislatura: int | None = None,
        pagina: int = 1,
        itens: int = 15,
    ) -> dict[str, Any]:
        return self.client.get(
            "/deputados",
            params={
                "nome": nome,
                "siglaUf": sigla_uf,
                "siglaPartido": sigla_partido,
                "idLegislatura": legislatura,
                "pagina": pagina,
                "itens": itens,
            },
        )

    def obter_deputado(self, id_deputado: int) -> dict[str, Any]:
        return self.client.get(f"/deputados/{id_deputado}")

    def obter_despesas(
        self,
        id_deputado: int,
        ano: int | None = None,
        mes: int | None = None,
        pagina: int = 1,
        itens: int = 50,
        ordem: str = "ASC",
        ordenar_por: str = "ano",
    ) -> dict[str, Any]:
        return self.client.get(
            f"/deputados/{id_deputado}/despesas",
            params={
                "ano": ano,
                "mes": mes,
                "pagina": pagina,
                "itens": itens,
                "ordem": ordem,
                "ordenarPor": ordenar_por,
            },
        )

    def obter_votacoes(
        self,
        id_deputado: int,
        ano: int | None = None,
        mes: int | None = None,
        pagina: int = 1,
        itens: int = 50,
    ) -> dict[str, Any]:
        return self.client.get(
            f"/deputados/{id_deputado}/votacoes",
            params={
                "ano": ano,
                "mes": mes,
                "pagina": pagina,
                "itens": itens,
            },
        )

    def obter_eventos(
        self,
        id_deputado: int,
        data_inicio: str | None = None,
        data_fim: str | None = None,
        pagina: int = 1,
        itens: int = 50,
    ) -> dict[str, Any]:
        return self.client.get(
            f"/deputados/{id_deputado}/eventos",
            params={
                "dataInicio": data_inicio,
                "dataFim": data_fim,
                "pagina": pagina,
                "itens": itens,
            },
        )

    def obter_proposicoes(
        self,
        id_deputado: int,
        ano: int | None = None,
        sigla_tipo: str | None = None,
        pagina: int = 1,
        itens: int = 50,
    ) -> dict[str, Any]:
        return self.client.get(
            f"/deputados/{id_deputado}/proposicoes",
            params={
                "ano": ano,
                "siglaTipo": sigla_tipo,
                "pagina": pagina,
                "itens": itens,
            },
        )

    def consulta_generica(self, path: str, query_params: dict[str, Any] | None = None) -> dict[str, Any]:
        normalized = path if path.startswith("/") else f"/{path}"
        return self.client.get(normalized, params=query_params or {})
