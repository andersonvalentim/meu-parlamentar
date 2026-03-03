# meu-parlamentar (MCP)

Servidor MCP em Python para consultas de dados legislativos publicos da Camara dos Deputados e do Senado Federal.

O foco do MCP e responder perguntas como:

- quem e o parlamentar;
- como ele tem atuado no processo legislativo;
- como ele vota;
- quais materias/proposicoes ele apresenta;
- quais sinais de atividade parlamentar aparecem nos dados oficiais.

## Fontes oficiais

- Camara dos Deputados API v2: `https://dadosabertos.camara.leg.br/api/v2`
- Camara Swagger UI: `https://dadosabertos.camara.leg.br/swagger/api.html`
- Senado Swagger UI: `https://legis.senado.leg.br/dadosabertos/api-docs/swagger-ui/index.html`
- Senado OpenAPI JSON (v3): `https://legis.senado.leg.br/dadosabertos/v3/api-docs`

## Requisitos

- Python `>= 3.10`
- `pip`

## Instalacao

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

## Configuracao

Copie e ajuste variaveis se necessario:

```bash
cp .env.example .env
```

Variaveis disponiveis:

- `CAMARA_BASE_URL`
- `SENADO_BASE_URL`
- `SENADO_OPENAPI_URL`
- `MEU_PARLAMENTAR_TIMEOUT_SECONDS`
- `MEU_PARLAMENTAR_USER_AGENT`
- `MCP_TRANSPORT` (padrao: `stdio`)

## Execucao local

```bash
source .venv/bin/activate
meu-parlamentar-mcp
```

Ou:

```bash
python3 -m meu_parlamentar_mcp.server
```

## Suporte para Claude Desktop (MCP)

Este projeto possui suporte para Claude via MCP em `stdio`.

### 1) Preparar ambiente do projeto

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

### 2) Configurar o Claude Desktop

- Abra o arquivo `claude_desktop_config.json` do Claude Desktop:
  - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Copie o exemplo de `docs/claude_desktop_config.example.json`.
- Substitua `"/ABSOLUTE/PATH/meu-parlamentar"` pelo caminho real do seu projeto.

O servidor e iniciado pelo script `scripts/run_claude_mcp.sh`, que aciona:

- `MCP_TRANSPORT=stdio`
- `python -m meu_parlamentar_mcp.server` dentro do virtualenv `.venv`

### 3) Reiniciar o Claude Desktop

Depois de salvar o arquivo de configuracao, reinicie o Claude Desktop para carregar o MCP.

## Ferramentas MCP expostas

### Metadados

- `listar_fontes_dados`

### Camara dos Deputados

- `camara_buscar_deputados`
- `camara_obter_deputado`
- `camara_obter_despesas_deputado`
- `camara_obter_votacoes_deputado`
- `camara_obter_eventos_deputado`
- `camara_obter_proposicoes_deputado`
- `camara_consulta_generica`

### Senado Federal

- `senado_listar_senadores_em_exercicio`
- `senado_buscar_senador_por_nome`
- `senado_obter_senador`
- `senado_obter_votacoes_senador`
- `senado_obter_autorias_senador`
- `senado_obter_mandatos_senador`
- `senado_pesquisar_materia`
- `senado_listar_operacoes_openapi`
- `senado_consulta_generica_v3`

## Exemplos de uso (conceitual)

### 1) Buscar deputado pelo nome

Chamar `camara_buscar_deputados` com:

```json
{
  "nome": "Tabata",
  "itens": 5
}
```

### 2) Ver votacoes de um deputado

Chamar `camara_obter_votacoes_deputado` com:

```json
{
  "id_deputado": 204379,
  "ano": 2025,
  "itens": 20
}
```

### 3) Buscar senador por nome

Chamar `senado_buscar_senador_por_nome` com:

```json
{
  "nome": "Humberto"
}
```

### 4) Ver votacoes do senador

Chamar `senado_obter_votacoes_senador` com:

```json
{
  "codigo": 4981,
  "ano": 2025
}
```

### 5) Descobrir novos endpoints no OpenAPI do Senado

Chamar `senado_listar_operacoes_openapi` com:

```json
{
  "filtro": "votacao"
}
```

### 6) Chamar endpoint v3 do Senado de forma generica

Chamar `senado_consulta_generica_v3` com:

```json
{
  "path": "/dadosabertos/senador/4981/votacoes",
  "query_params_json": "{\"ano\": 2025}"
}
```

## Qualidade e limites

- Os dados sao publicos e dependem da disponibilidade das APIs oficiais.
- O servidor aplica timeout configuravel e retorna erros HTTP de forma explicita.
- O MCP foi desenhado para expansao incremental do mapeamento de endpoints.

## Documentacao adicional

- Mapeamento inicial de endpoints: `docs/MAPEAMENTO_APIS.md`
- Exemplo de configuracao de cliente MCP: `docs/exemplo-mcp-config.json`
- Exemplo para Claude Desktop: `docs/claude_desktop_config.example.json`

## Licenca

Uso publico para dados publicos. Ajuste para a licenca de sua organizacao se necessario.
