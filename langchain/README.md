# Módulo: LangChain

Notebooks do módulo de **LangChain** do *The AI Engineer Course* (365 Data Science): API de chat, Model I/O, output parsers, LCEL e um pipeline completo de RAG com Chroma.

Os modelos de chat e de embeddings rodam localmente no [Ollama](https://ollama.com): **Qwen3** (`qwen3:8b`) e **`qwen3-embedding:0.6b`**. Não é preciso chave de API.

## Conteúdo

Cada notebook reúne as aulas de uma seção do curso, com um heading por aula.

| # | Notebook | Aulas |
| --- | --- | --- |
| 01 | [The OpenAI API](notebooks/01_openai_api.ipynb) | Chatbot sarcástico com mensagem de sistema; `max_tokens`, `temperature`, `seed` e streaming |
| 02 | [Model I/O](notebooks/02_model_io.ipynb) | Chat model; mensagens de sistema, humanas e de IA; prompt templates; chat prompt templates; few-shot; `LLMChain` |
| 03 | [Output Parsers](notebooks/03_output_parsers.ipynb) | String, lista separada por vírgulas e datetime |
| 04 | [LCEL](notebooks/04_lcel.ipynb) | Piping, batching, streaming, `Runnable`/`RunnableSequence`, `RunnablePassthrough`, grafos, `RunnableParallel`, `RunnableLambda` e o decorator `@chain` |
| 05 | [RAG](notebooks/05_rag.ipynb) | **Indexing:** loaders de PDF e DOCX, splitters por caractere e por Markdown, embeddings, Chroma e gerenciamento de documentos. **Retrieval:** similarity search, MMR e retriever. **Generation:** stuffing e geração da resposta |

## Estrutura

```text
langchain/
├── notebooks/         # um notebook por seção do curso
├── data/              # documentos usados no RAG
├── vectorstore/       # banco do Chroma criado pelo notebook 05 (gerado, fora do git)
└── requirements.txt   # versões dos pacotes
```

## Como configurar o ambiente

### 1. Instalar o Ollama e baixar os modelos

No macOS, com o [Homebrew](https://brew.sh). Para outros sistemas, veja [ollama.com/download](https://ollama.com/download).

```bash
brew install ollama
brew services start ollama          # deixa o servidor rodando em segundo plano

ollama pull qwen3:8b                # modelo de chat (~5 GB)
ollama pull qwen3-embedding:0.6b    # modelo de embeddings (~640 MB)
```

### 2. Criar o ambiente conda

```bash
conda create --name langchain_env python=3.10
conda activate langchain_env
pip install -r requirements.txt
python -m ipykernel install --user --name=langchain_env
```

Abra o Jupyter **a partir da pasta `notebooks/`**, porque o notebook 05 lê os documentos de `../data/`. Escolha o kernel `langchain_env`.

## Observações

- **Modelos:** `ChatOllama` e `OllamaEmbeddings` vêm do pacote `langchain-ollama`. No `ChatOllama`, o limite de tokens se chama `num_predict`.
- **Notebook 01:** as aulas são sobre a biblioteca `openai`. O código usa `openai.OpenAI` apontando para a API compatível do Ollama (`http://localhost:11434/v1`).
- **`reasoning=False` / `reasoning_effort="none"`:** desliga o modo de raciocínio do Qwen3. Sem isso, o raciocínio consome o limite de tokens (100 na maioria das aulas) e a resposta pode vir vazia ou cortada.
- **Imports do LangChain 1.x:** `LLMChain` e `DatetimeOutputParser` vêm do `langchain-classic`, e o `Chroma` vem do `langchain-chroma`.
- **Notebook 05:** o banco em `../vectorstore/` é apagado e recriado a cada execução, para não duplicar os documentos. A aula de gerenciamento de documentos usa os IDs gerados pelo próprio Chroma nessa execução.

## Créditos

As aulas e os documentos acompanham o módulo de LangChain do *The AI Engineer Course* da 365 Data Science.
