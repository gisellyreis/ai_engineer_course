# The AI Engineer Course

Notebooks, exercícios práticos e projetos do **[The AI Engineer Course 2026: Complete AI Engineer Bootcamp](https://www.udemy.com/course/the-ai-engineer-course-complete-ai-engineer-bootcamp/)**, da 365 Data Science: do processamento de linguagem natural clássico a agentes com LLMs, bancos de dados vetoriais e reconhecimento de fala.

Os módulos que usam LLMs rodam com modelos abertos e gratuitos (**Qwen3** via [Ollama](https://ollama.com)), sem chave de API.

## Módulos

| Módulo | Conteúdo |
| --- | --- |
| [Introdução ao NLP](nlp/) | Pré-processamento de texto, POS/NER, análise de sentimento, Bag of Words e TF-IDF, topic modelling (LDA/LSA) e [projeto final de detecção de fake news](nlp/notebooks/14_final_project_fake_news.ipynb) |
| [LLMs](llm/) | Geração de texto e RAG simples com Qwen3, pipelines e tokenizers do Hugging Face, QA com BERT e fine-tuning do XLNet |
| [LangChain](langchain/) | Model I/O, output parsers, LCEL e [pipeline de RAG com Chroma](langchain/notebooks/05_rag.ipynb) |
| [LangGraph](langgraph/) | Grafos com estado, arestas condicionais, gerenciamento de mensagens e memória com `InMemorySaver` e SQLite |
| [Bancos de dados vetoriais](vector_databases/) | Embeddings com Sentence Transformers, índices no Pinecone e busca semântica em um catálogo de cursos |
| [Reconhecimento de fala](speech_recognition/) | Espectrogramas, transcrição com Google Web Speech API e Whisper, WER/CER e text-to-speech |
| [LLM Engineering](llm_prototype/) | Simulador de entrevista de emprego em Streamlit, com feedback gerado pelo LLM |

Cada módulo tem seu próprio `README.md` com o conteúdo e as instruções para configurar o ambiente e rodar os notebooks.

## Estrutura

```text
ai_engineer_course/
├── nlp/                  # Processamento de Linguagem Natural
├── llm/                  # Large Language Models
├── langchain/            # LangChain
├── langgraph/            # LangGraph
├── vector_databases/     # Bancos de dados vetoriais (Pinecone)
├── speech_recognition/   # Reconhecimento de fala
└── llm_prototype/        # Protótipo de aplicação com LLM (Streamlit)
```

## Tecnologias

Python · Jupyter · pandas · NLTK · spaCy · scikit-learn · Gensim · Hugging Face Transformers · PyTorch · LangChain · LangGraph · Ollama · Qwen3 · FAISS · Chroma · Pinecone · Sentence Transformers · librosa · Whisper · Streamlit
