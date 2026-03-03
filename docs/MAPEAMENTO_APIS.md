# Mapeamento inicial de APIs - MCP meu-parlamentar

Este documento registra os endpoints inicialmente mapeados no MCP e o racional do mapeamento para os cenarios principais:

- consulta de parlamentar (deputado e senador);
- acompanhamento de votacoes;
- acompanhamento de autoria/proposicoes;
- avaliacao de atividade legislativa.

## Fontes oficiais

- Camara dos Deputados (REST v2): `https://dadosabertos.camara.leg.br/api/v2`
- Swagger da Camara: `https://dadosabertos.camara.leg.br/swagger/api.html`
- Senado Federal (Dados Abertos): `https://legis.senado.leg.br/dadosabertos`
- Swagger UI do Senado: `https://legis.senado.leg.br/dadosabertos/api-docs/swagger-ui/index.html`
- OpenAPI 3.1 do Senado: `https://legis.senado.leg.br/dadosabertos/v3/api-docs`

## Endpoints da Camara mapeados

### Parlamentares

- `GET /deputados`
- `GET /deputados/{id}`

### Atividade legislativa e participacao

- `GET /deputados/{id}/votacoes`
- `GET /deputados/{id}/proposicoes`
- `GET /deputados/{id}/eventos`

### Transparencia orcamentaria

- `GET /deputados/{id}/despesas`

### Expansao incremental

- `camara_consulta_generica`: permite chamar qualquer endpoint da API v2 sem alterar codigo-fonte do servidor.

## Endpoints do Senado mapeados

### Parlamentares

- `GET /senador/lista/atual.json`
- `GET /senador/{codigo}.json`
- `GET /senador/{codigo}/mandatos.json`

### Atividade legislativa

- `GET /senador/{codigo}/votacoes.json`
- `GET /senador/{codigo}/autorias.json`
- `GET /materia/pesquisa/lista.json`

### Mapeamento orientado por Swagger/OpenAPI

- `senado_listar_operacoes_openapi`: lista operacoes diretamente do OpenAPI 3.1.
- `senado_consulta_generica_v3`: executa chamadas para endpoints `v3` com prefixo `/dadosabertos`.

## Criterios de desenho do MCP

1. Priorizar consultas com alto valor analitico para perfil legislativo.
2. Manter baixo acoplamento com endpoints especificos por meio de ferramentas genericas.
3. Permitir evolucao continua do mapeamento com base no OpenAPI do Senado.
4. Garantir retorno JSON padronizado para consumo por agentes e aplicacoes.

## Proximos mapeamentos recomendados

- Camara: proposicoes por autor com filtros tematicos e tramitacao.
- Camara: votacoes por proposicao e detalhamento de orientacao de bancadas.
- Senado: endpoints v3 de plenario e votacoes nominais por periodo.
- Senado: distribuicao de materias por comissao e fluxo de relatorias.
