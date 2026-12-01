# Módulo: LLMs (Large Language Models)

Notebooks que fiz durante o módulo de **LLMs** do *The AI Engineer Course* (365 Data Science).
O módulo cobre a API de modelos de chat, LangChain com FAISS e a biblioteca Hugging Face Transformers (BERT, XLNet).

> 💸 **Versão 100% gratuita.** Os notebooks originais usam a API paga da OpenAI. Aqui eles foram adaptados para o **Qwen3** (`qwen3:8b`) e para embeddings **`qwen3-embedding:0.6b`**, rodando localmente no [Ollama](https://ollama.com), sem chave de API e sem custo.

## Conteúdo

| # | Notebook | Tema | Dataset |
|---|----------|------|---------|
| 01 | [Modelos GPT (com Qwen)](notebooks/01_gpt_models.ipynb) | Geração de texto, temperatura, resumo de palavras-chave, chatbot com few-shot e RAG simples com LangChain + FAISS | Página de cursos do 365 Data Science |
| 02 | [Hugging Face Transformers](notebooks/02_huggingface_transformers.ipynb) | Pipelines (sentimento, NER, zero-shot), tokenizers do BERT e do XLNet, inferência com PyTorch, salvar e carregar modelos | — |
| 03 | [Perguntas e respostas com BERT](notebooks/03_bert_question_answering.ipynb) | Modelo de QA treinado no SQuAD, logits de início e fim da resposta, FAQ bot, RoBERTa e DistilBERT | — |
| 04 | [Classificação de texto com XLNet](notebooks/04_xlnet_text_classification.ipynb) | Limpeza e balanceamento dos dados, tokenização e fine-tuning do XLNet para classificar emoções | `emotion-labels-*.csv` |

## Estrutura

```
llm/
├── notebooks/         # notebooks numerados na ordem do curso
├── data/              # datasets usados nos exercícios
├── models/            # modelos salvos pelos notebooks 02 e 04 (gerado, fora do git)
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

O `qwen3:8b` roda bem com 16 GB de RAM. Com menos memória, use o `qwen3:4b` e troque o valor de `MODEL` no início do notebook 01.

### 2. Criar o ambiente conda

```bash
conda create --name llms_course_env python=3.11
conda activate llms_course_env
pip install -r requirements.txt
python -m ipykernel install --user --name=llms_course_env
```

Depois abra o Jupyter **a partir da pasta `notebooks/`**, porque os notebooks leem os dados de `../data/` e salvam os modelos em `../models/`. Escolha o kernel `llms_course_env`.

### 3. Testar

```bash
ollama run qwen3:8b "Say hi" --think=false
python -c "from openai import OpenAI; import langchain_ollama, faiss, transformers, torch, datasets; print('ok')"
```

## Diferenças em relação ao curso

- **OpenAI → Ollama (notebook 01):** o Ollama tem uma API compatível com a da OpenAI, então o código continua usando `from openai import OpenAI`, apontando para `http://localhost:11434/v1`. A Responses API (`client.responses.create`), usada na versão atualizada da aula, não existe no Ollama, então as células usam `client.chat.completions.create`.
- **`reasoning_effort="none"` / `reasoning=False`:** o Qwen3 "pensa" antes de responder, e esse raciocínio consome o limite de tokens. Com limites pequenos (10 ou 50 tokens), a resposta viria vazia.
- **Versões dos pacotes:** o `requirements.txt` não é igual à lista das instruções originais. As versões antigas (`openai==0.28`, `langchain==0.0.297`) não rodam a versão atualizada dos notebooks. Também foram fixados `numpy==1.26.4` e `pyarrow==18.1.0`, porque o `pandas==2.0.0` e o `faiss-cpu==1.7.4` não funcionam com NumPy 2.
- **Pacote `config` removido:** as instruções do curso pedem `config==0.5.1`, que tem o mesmo nome do `config.py` usado para guardar a chave da OpenAI e causava `AttributeError: module 'config' has no attribute 'api_key'`. Sem a OpenAI, nenhum notebook precisa mais de chave.
- **XLNet (notebook 04):** corrigido um `KeyError` aleatório na última célula. `val_split` mantém o índice original do DataFrame, então a amostra agora é escolhida com `.iloc`.

## Créditos

Os notebooks e datasets acompanham o módulo de LLMs do *The AI Engineer Course* da 365 Data Science.
