# IBM Building AI Agents

Projeto de estudos baseado no curso da IBM **Building AI Agents**. Cada módulo apresenta novos conceitos e demonstra como construir agentes com LangChain.

## Conteúdo

- [Módulo 1: agente de matemática e Wikipédia](#módulo-1-agente-de-matemática-e-wikipédia)
- [Módulo 2: ciência de dados com LLM](#módulo-2-ciência-de-dados-com-llm)
- [Módulo 3: agente interativo com tool calling](#módulo-3-agente-interativo-com-tool-calling)
- [Pré-requisitos](#pré-requisitos)
- [Configuração](#configuração)
- [Como executar](#como-executar)
- [Testes](#testes)
- [Estrutura do projeto](#estrutura-do-projeto)

## Módulo 1: agente de matemática e Wikipédia

Um agente LangChain capaz de buscar informações na Wikipédia e realizar operações aritméticas com ferramentas dedicadas:

- soma;
- multiplicação;
- subtração;
- divisão;
- busca na Wikipédia.

O script de exemplo faz quatro consultas sobre a população de países e combina a informação encontrada com cálculos aritméticos.

## Módulo 2: ciência de dados com LLM

O **DataWizard** é um assistente interativo que analisa arquivos CSV locais. Ele pode:

- descobrir os CSV disponíveis;
- carregar e armazenar DataFrames em cache;
- mostrar dimensões, colunas e tipos de dados;
- executar `head`, `tail`, `describe` e `info`;
- treinar um modelo `RandomForestClassifier`;
- treinar um modelo `RandomForestRegressor`.

Os datasets de exemplo estão em `module-2/`:

- `classification-dataset.csv`;
- `regression-dataset.csv`.

O modelo de classificação retorna acurácia. O modelo de regressão retorna R² e erro quadrático médio.

## Módulo 3: agente interativo com tool calling

O Módulo 3 implementa um agente que decide quando chamar ferramentas, envia os argumentos definidos pelo modelo e usa o histórico da conversa para gerar a resposta final.

As ferramentas disponíveis são:

- `add`: soma dois inteiros;
- `subtract`: subtrai dois inteiros;
- `multiply`: multiplica dois inteiros;
- `calculate_tip`: calcula o valor da gorjeta.

O agente pode processar várias chamadas de ferramenta em uma única execução e mantém o contexto com `HumanMessage`, `AIMessage` e `ToolMessage`.

## Pré-requisitos

- Python 3.10 ou superior;
- uma chave da API da OpenAI;
- acesso ao modelo configurado em `module-1/llm.py` e `module-2/llm.py`;
- conexão com a internet para os módulos que usam a API da OpenAI ou a Wikipédia.

O uso da API da OpenAI pode gerar cobranças separadas.

## Configuração

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz do projeto e informe a chave da OpenAI:

```env
OPENAI_API_KEY=your_api_key_here
```

Para registrar os testes no LangSmith, adicione também:

```env
LANGSMITH_API_KEY=your_langsmith_key_here
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com
```

O tracing do LangSmith é opcional. O endpoint acima é para workspaces na região da Europa; para a região dos EUA, use `https://api.smith.langchain.com`. Também são aceitos arquivos `.env` dentro dos diretórios dos módulos como fallback.

Não confirme o arquivo `.env` no Git nem publique suas chaves.

## Como executar

### Módulo 1

Na raiz do projeto:

```powershell
python module-1/user_prompt.py
```

### Módulo 2

Na raiz do projeto:

```powershell
python module-2/user_prompt.py
```

Exemplos de perguntas:

```text
Liste os datasets disponíveis.
Resuma o classification-dataset.csv.
Mostre as primeiras linhas do regression-dataset.csv.
Avalie o classification-dataset.csv usando a coluna target.
Avalie o regression-dataset.csv usando a coluna target.
```

Digite `exit` ou `quit` para encerrar o DataWizard.

### Módulo 3

Na raiz do projeto:

```powershell
python modulo-3/user_prompt.py
```

Exemplos de perguntas:

```text
Quanto é 3 mais 2?
Quanto é 10 menos 3?
Multiplique 6 por 7.
Quanto devo dar de gorjeta em uma conta de R$ 120 com 15%?
```

## Testes

### Módulo 1

```powershell
cd module-1
python -m pytest -vv test
```

Os testes do agente chamam o modelo configurado da OpenAI e podem gerar custos de API. Os testes das ferramentas incluem mocks para a Wikipédia.

### Módulo 2

Os testes do Módulo 2 usam os datasets locais e não exigem chave da API:

```powershell
python -m pytest -vv module-2/test
```

### Módulo 3

Os testes das ferramentas e do fluxo de tool calling não exigem chave da API:

```powershell
python -m pytest -vv modulo-3/test
```

Execute toda a suíte de testes a partir da raiz:

```powershell
python -m pytest -vv
```

## Estrutura do projeto

```text
.
├── module-1/
│   ├── agent.py                 # cria o agente e registra as ferramentas
│   ├── calculation_tools.py     # operações aritméticas
│   ├── wikipedia_tool.py        # busca na Wikipédia
│   ├── llm.py                   # configuração do modelo
│   ├── user_prompt.py           # exemplos e ponto de entrada
│   └── test/                    # testes das ferramentas e do agente
└── module-2/
    ├── agent.py                 # cria o DataWizard
    ├── data_tools.py            # descoberta e análise de CSV
    ├── llm.py                   # configuração do modelo
    ├── user_prompt.py           # interface interativa
    ├── classification-dataset.csv
    ├── regression-dataset.csv
    └── test/                    # testes offline de dados e modelos
├── modulo-3/
    ├── agent.py                 # agente com tool calling manual
    ├── llm.py                   # configuração do modelo
    ├── tools.py                 # ferramentas aritméticas e de gorjeta
    ├── user_prompt.py           # interface interativa
    └── test/                    # testes offline das ferramentas e do agente
```

## Progresso

- [x] Módulo 1 — agente de matemática e Wikipédia;
- [x] Módulo 2 — análise de CSV e avaliação de modelos;
- [x] Módulo 3 — agente interativo com tool calling;
- [ ] Próximos módulos do curso.

