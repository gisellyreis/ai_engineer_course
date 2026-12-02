# Módulo: LangGraph

Notebooks do módulo de **LangGraph** do *The AI Engineer Course* (365 Data Science): grafos com estado, arestas condicionais, gerenciamento de mensagens e memória de curto e longo prazo.

O modelo de chat roda localmente no [Ollama](https://ollama.com): **Qwen3** (`qwen3:8b`). Não é preciso chave de API.

## Conteúdo

| # | Notebook | Tema |
| --- | --- | --- |
| 01 | [Primeiro grafo](notebooks/01_first_graph.ipynb) | Estado com `TypedDict`, nó de chatbot, `StateGraph`, `START`/`END` e compilação |
| 02 | [Arestas condicionais](notebooks/02_conditional_edges.ipynb) | Função de roteamento e loop de perguntas |
| 03 | [Reducers](notebooks/03_reducer_functions.ipynb) | `Annotated` + `add_messages` para acumular o histórico |
| 04 | [MessagesState](notebooks/04_messages_state.ipynb) | Estado de mensagens pronto do LangGraph |
| 05 | [RemoveMessage](notebooks/05_remove_messages.ipynb) | Remoção de mensagens do estado pelo id |
| 06 | [Trimming](notebooks/06_trimming_messages.ipynb) | Mantém só as últimas mensagens no contexto |
| 07 | [Sumarização](notebooks/07_summarizing_messages.ipynb) | Substitui o histórico por um resumo atualizado a cada rodada |
| 08 | [Memória de curto prazo](notebooks/08_short_term_memory.ipynb) | `InMemorySaver` e threads independentes (`thread_id`) |
| 09 | [StateSnapshot](notebooks/09_state_snapshot.ipynb) | Histórico de estados do grafo com `get_state_history` |
| 10 | [Memória de longo prazo](notebooks/10_long_term_memory_sqlite.ipynb) | `SqliteSaver`: estado persistido em banco SQLite |

## Estrutura

```text
langgraph/
├── notebooks/         # um notebook por aula, na ordem do curso
└── requirements.txt   # versões dos pacotes
```

## Como configurar o ambiente

### 1. Instalar o Ollama e baixar o modelo

```bash
brew install ollama
brew services start ollama
ollama pull qwen3:8b                # modelo de chat (~5 GB)
```

### 2. Criar o ambiente conda

```bash
conda create --name langgraph_env python=3.11
conda activate langgraph_env
pip install -r requirements.txt
python -m ipykernel install --user --name=langgraph_env
```

Abra o Jupyter **a partir da pasta `notebooks/`** e escolha o kernel `langgraph_env`.

## Observações

- **Modelo:** `ChatOllama`, do pacote `langchain-ollama`, com `num_predict=100` (limite de tokens) e `reasoning=False`, que desliga o modo de raciocínio do Qwen3 para a resposta caber no limite.
- **Notebooks 08 a 10:** o grafo é chamado mais de uma vez. A mesma thread lembra o nome do usuário, e uma thread nova não lembra.
- **Notebook 10:** cria o banco `langgraph.db` na pasta `notebooks/` (fora do git).
- **Notebook 07:** a célula `test_state["summary"]` gera um `KeyError` de propósito, para mostrar por que o código usa `state.get("summary", "")`.

## Créditos

As aulas acompanham o módulo de LangGraph do *The AI Engineer Course* da 365 Data Science.
