# Módulo: LangChain

Notebooks que fiz durante o módulo de **LangChain** do *The AI Engineer Course* (365 Data Science): API de chat, Model I/O, output parsers, LCEL e um pipeline completo de RAG com Chroma.

> 💸 **Versão 100% gratuita.** As aulas originais usam a API paga da OpenAI (`gpt-4`, `text-embedding-ada-002`). Aqui elas foram adaptadas para o **Qwen3** (`qwen3:8b`) e para embeddings **`qwen3-embedding:0.6b`**, rodando localmente no [Ollama](https://ollama.com), sem chave de API e sem custo.

## Conteúdo

O curso tem um notebook por aula, e quase todos repetem o mesmo código de preparação. Aqui as aulas de cada seção foram juntadas num único notebook, com um heading por aula.

| # | Notebook | Aulas |
|---|----------|-------|
| 01 | [The OpenAI API](notebooks/01_openai_api.ipynb) | Chatbot sarcástico com mensagem de sistema; `max_tokens`, `temperature`, `seed` e streaming |
| 02 | [Model I/O](notebooks/02_model_io.ipynb) | Chat model; mensagens de sistema, humanas e de IA; prompt templates; chat prompt templates; few-shot; `LLMChain` |
| 03 | [Output Parsers](notebooks/03_output_parsers.ipynb) | String, lista separada por vírgulas e datetime |
| 04 | [LCEL](notebooks/04_lcel.ipynb) | Piping, batching, streaming, `Runnable`/`RunnableSequence`, `RunnablePassthrough`, grafos, `RunnableParallel`, `RunnableLambda` e o decorator `@chain` |
| 05 | [RAG](notebooks/05_rag.ipynb) | **Indexing:** loaders de PDF e DOCX, splitters por caractere e por Markdown, embeddings, Chroma e gerenciamento de documentos. **Retrieval:** similarity search, MMR e retriever. **Generation:** stuffing e geração da resposta |

## Estrutura

```
langchain/
├── notebooks/         # um notebook por seção do curso
├── data/              # documentos usados no RAG
├── vectorstore/       # banco do Chroma criado pelo notebook 05 (gerado, fora do git)
└── requirements.txt   # versões dos pacotes
```

O PDF `Introduction_to_Data_and_Data_Science.pdf` é material do curso e não está no repositório. Sem ele, pule a seção *Document Loading with PyPDF Loader* do notebook 05: o restante usa os arquivos `.docx`.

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

## Diferenças em relação ao curso

- **`ChatOpenAI` → `ChatOllama`** e **`OpenAIEmbeddings` → `OllamaEmbeddings`**, do pacote `langchain-ollama`. No `ChatOllama`, o `max_tokens` se chama `num_predict`.
- **Notebook 01:** as aulas são sobre a biblioteca `openai` em si. Como o Ollama tem uma API compatível com a da OpenAI, o código continua usando `openai.OpenAI`, só que apontando para `http://localhost:11434/v1`.
- **`reasoning=False` / `reasoning_effort="none"`:** desliga o modo de raciocínio do Qwen3. Sem isso, o raciocínio consome o limite de tokens (100 na maioria das aulas) e a resposta pode vir vazia ou cortada.
- **Imports do LangChain 1.x:** `LLMChain` e `DatetimeOutputParser` saíram do pacote `langchain` e agora vêm do `langchain-classic`. O `Chroma` vem do `langchain-chroma`.
- **IDs do Chroma:** a aula de gerenciamento de documentos usa IDs fixos copiados do banco do instrutor. Como o Chroma gera IDs aleatórios, o notebook usa os IDs do banco criado na hora.
- **Banco recriado a cada execução:** o notebook apaga `../vectorstore/` antes de criar o Chroma, para não duplicar os documentos quando é rodado de novo.

## Créditos

As aulas e os documentos acompanham o módulo de LangChain do *The AI Engineer Course* da 365 Data Science.
