"""Servidor MCP do projeto meu-parlamentar."""

from __future__ import annotations

import json
import os
from typing import Any

from mcp.server.fastmcp import FastMCP

from .camara import CamaraService
from .senado import SenadoService

mcp = FastMCP(
    name="meu-parlamentar",
    instructions=(
        "Servidor MCP para consultas publicas da Camara dos Deputados e do Senado Federal. "
        "Use as ferramentas para investigar parlamentares, votacoes, proposicoes e autoria legislativa."
    ),
)

camara = CamaraService()
senado = SenadoService()


def _parse_json_dict(raw: str | None) -> dict[str, Any]:
    if not raw:
        return {}
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError("O valor informado precisa ser um JSON object.")
    return value


@mcp.tool()
def listar_fontes_dados() -> dict[str, Any]:
    """Retorna as fontes oficiais de dados usadas pelo MCP."""
    return {
        "camara": {
            "baseUrl": "https://dadosabertos.camara.leg.br/api/v2",
            "documentacao": "https://dadosabertos.camara.leg.br/swagger/api.html",
        },
        "senado": {
            "baseUrlLegado": "https://legis.senado.leg.br/dadosabertos",
            "swaggerUi": "https://legis.senado.leg.br/dadosabertos/api-docs/swagger-ui/index.html",
            "openApiJson": "https://legis.senado.leg.br/dadosabertos/v3/api-docs",
        },
    }


@mcp.tool()
def camara_buscar_deputados(
    nome: str | None = None,
    sigla_uf: str | None = None,
    sigla_partido: str | None = None,
    legislatura: int | None = None,
    pagina: int = 1,
    itens: int = 15,
) -> dict[str, Any]:
    """Busca deputados por nome, UF, partido ou legislatura."""
    return camara.buscar_deputados(
        nome=nome,
        sigla_uf=sigla_uf,
        sigla_partido=sigla_partido,
        legislatura=legislatura,
        pagina=pagina,
        itens=itens,
    )


@mcp.tool()
def camara_obter_deputado(id_deputado: int) -> dict[str, Any]:
    """Retorna detalhes de um deputado especifico."""
    return camara.obter_deputado(id_deputado=id_deputado)


@mcp.tool()
def camara_obter_despesas_deputado(
    id_deputado: int,
    ano: int | None = None,
    mes: int | None = None,
    pagina: int = 1,
    itens: int = 50,
    ordem: str = "ASC",
    ordenar_por: str = "ano",
) -> dict[str, Any]:
    """Retorna despesas do deputado na cota parlamentar (CEAP)."""
    return camara.obter_despesas(
        id_deputado=id_deputado,
        ano=ano,
        mes=mes,
        pagina=pagina,
        itens=itens,
        ordem=ordem,
        ordenar_por=ordenar_por,
    )


@mcp.tool()
def camara_obter_votacoes_deputado(
    id_deputado: int,
    ano: int | None = None,
    mes: int | None = None,
    pagina: int = 1,
    itens: int = 50,
) -> dict[str, Any]:
    """Retorna votacoes em que o deputado participou."""
    return camara.obter_votacoes(
        id_deputado=id_deputado,
        ano=ano,
        mes=mes,
        pagina=pagina,
        itens=itens,
    )


@mcp.tool()
def camara_obter_eventos_deputado(
    id_deputado: int,
    data_inicio: str | None = None,
    data_fim: str | None = None,
    pagina: int = 1,
    itens: int = 50,
) -> dict[str, Any]:
    """Retorna eventos (sessoes/reunioes) com presenca do deputado."""
    return camara.obter_eventos(
        id_deputado=id_deputado,
        data_inicio=data_inicio,
        data_fim=data_fim,
        pagina=pagina,
        itens=itens,
    )


@mcp.tool()
def camara_obter_proposicoes_deputado(
    id_deputado: int,
    ano: int | None = None,
    sigla_tipo: str | None = None,
    pagina: int = 1,
    itens: int = 50,
) -> dict[str, Any]:
    """Retorna proposicoes relacionadas ao deputado."""
    return camara.obter_proposicoes(
        id_deputado=id_deputado,
        ano=ano,
        sigla_tipo=sigla_tipo,
        pagina=pagina,
        itens=itens,
    )


@mcp.tool()
def camara_consulta_generica(path: str, query_params_json: str = "{}") -> dict[str, Any]:
    """
    Executa consulta generica na API da Camara.

    Args:
        path: caminho relativo, ex.: "/deputados/204379/votacoes".
        query_params_json: JSON object serializado em string.
    """
    return camara.consulta_generica(path=path, query_params=_parse_json_dict(query_params_json))


@mcp.tool()
def senado_listar_senadores_em_exercicio() -> dict[str, Any]:
    """Lista parlamentares do Senado em exercicio."""
    return senado.listar_senadores_em_exercicio()


@mcp.tool()
def senado_buscar_senador_por_nome(nome: str) -> dict[str, Any]:
    """Busca senadores em exercicio por nome parlamentar ou nome civil."""
    return senado.buscar_senador_por_nome(nome=nome)


@mcp.tool()
def senado_obter_senador(codigo: int) -> dict[str, Any]:
    """Retorna dados detalhados de um senador."""
    return senado.obter_senador(codigo=codigo)


@mcp.tool()
def senado_obter_votacoes_senador(
    codigo: int,
    ano: int | None = None,
    mes: int | None = None,
    pagina: int | None = None,
) -> dict[str, Any]:
    """Retorna votacoes associadas ao senador."""
    return senado.obter_votacoes_senador(codigo=codigo, ano=ano, mes=mes, pagina=pagina)


@mcp.tool()
def senado_obter_autorias_senador(
    codigo: int,
    ano: int | None = None,
    pagina: int | None = None,
) -> dict[str, Any]:
    """Retorna materias/proposicoes de autoria do senador."""
    return senado.obter_autorias_senador(codigo=codigo, ano=ano, pagina=pagina)


@mcp.tool()
def senado_obter_mandatos_senador(codigo: int) -> dict[str, Any]:
    """Retorna historico de mandatos do senador."""
    return senado.obter_mandatos_senador(codigo=codigo)


@mcp.tool()
def senado_pesquisar_materia(
    sigla: str | None = None,
    numero: int | None = None,
    ano: int | None = None,
    nome_autor: str | None = None,
    pagina: int | None = None,
) -> dict[str, Any]:
    """Pesquisa materias legislativas no Senado."""
    return senado.pesquisar_materia(
        sigla=sigla,
        numero=numero,
        ano=ano,
        nome_autor=nome_autor,
        pagina=pagina,
    )


@mcp.tool()
def senado_listar_operacoes_openapi(filtro: str | None = None) -> dict[str, Any]:
    """
    Lista operacoes da especificacao OpenAPI 3.1 do Senado.

    Use esta ferramenta para mapear novas consultas de forma segura e incremental.
    """
    return senado.listar_operacoes_openapi(filtro=filtro)


@mcp.tool()
def senado_consulta_generica_v3(path: str, query_params_json: str = "{}") -> dict[str, Any]:
    """
    Executa consulta generica nos endpoints v3 do Senado.

    Args:
        path: caminho absoluto ou relativo ao prefixo /dadosabertos.
              Ex.: "/dadosabertos/senador/4981/votacoes".
        query_params_json: JSON object serializado em string.
    """
    return senado.consulta_generica_v3(path=path, query_params=_parse_json_dict(query_params_json))


def main() -> None:
    transport = os.getenv("MCP_TRANSPORT", "stdio")
    mcp.run(transport=transport)


if __name__ == "__main__":
    main()
