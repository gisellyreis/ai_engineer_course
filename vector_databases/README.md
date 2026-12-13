# Módulo: Bancos de Dados Vetoriais

Notebooks do módulo de **Vector Databases** do *The AI Engineer Course* (365 Data Science): embeddings com Sentence Transformers, índices no [Pinecone](https://www.pinecone.io) e busca semântica em um catálogo de cursos.

## Conteúdo

| # | Notebook | Tema | Dataset |
| --- | --- | --- | --- |
| 01 | [Introdução ao Pinecone](notebooks/01_pinecone_intro.ipynb) | Conexão, criação e exclusão de índices (dimensão e métrica) e upsert de vetores | — |
| 02 | [FineWeb no Pinecone](notebooks/02_fineweb_vector_db.ipynb) | Dataset em streaming do Hugging Face, embeddings com `all-MiniLM-L6-v2` e upsert em lotes de 10.000 textos | [FineWeb](https://huggingface.co/datasets/HuggingFaceFW/fineweb) |
| 03 | [Busca semântica nos cursos](notebooks/03_courses_semantic_search.ipynb) | Pré-processamento das descrições, embeddings, upsert e consulta por similaridade | `course_descriptions.csv` |
| 04 | [Troca do modelo de embeddings](notebooks/04_courses_embedding_model.ipynb) | Mesmo pipeline com `multi-qa-distilbert-cos-v1` (768 dimensões), para comparar com o notebook 03 | `course_descriptions.csv` |
| 05 | [Busca em cursos e seções](notebooks/05_course_sections_semantic_search.ipynb) | Um vetor por seção, com metadados devolvidos na busca | `course_section_descriptions.csv` |
| 06 | [Embeddings ponderados por curso](notebooks/06_course_description_weighted.ipynb) | Trabalho prático: um vetor por curso, combinando pesos para nome do curso, seções e demais campos | `course_section_descriptions.csv` |
| 07 | [Embeddings ponderados por seção](notebooks/07_course_sections_weighted.ipynb) | Um vetor por seção, com pesos para nome do curso, nome e descrição da seção | `course_section_descriptions.csv` |

## Estrutura

```text
vector_databases/
├── notebooks/         # notebooks numerados na ordem do curso
├── data/              # catálogo de cursos e seções (CSV)
├── .env.example       # modelo do arquivo com a chave do Pinecone
└── requirements.txt   # versões dos pacotes
```

## Como configurar o ambiente

### 1. Chave do Pinecone

Crie uma conta gratuita no [Pinecone](https://app.pinecone.io), gere uma API key e salve em um arquivo `.env` nesta pasta, no formato do `.env.example`:

```bash
cp .env.example .env    # depois edite o .env com a sua chave
```

O `.env` fica fora do git.

### 2. Criar o ambiente conda

Os notebooks usam o mesmo ambiente do módulo [LangChain](../langchain/), com os pacotes deste módulo:

```bash
conda activate langchain_env
pip install -r requirements.txt
```

Abra o Jupyter **a partir da pasta `notebooks/`**, porque os notebooks leem os dados de `../data/`. Escolha o kernel `langchain_env`.

## Créditos

Os notebooks e datasets acompanham o módulo de Vector Databases do *The AI Engineer Course* da 365 Data Science.
