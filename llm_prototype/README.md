# Módulo: LLM Engineering (protótipo)

Protótipo do módulo de **LLM Engineering** do *The AI Engineer Course* (365 Data Science): um **simulador de entrevista de emprego** em Streamlit. Um LLM faz o papel de recrutador e, no fim, dá uma nota e um feedback sobre o desempenho do candidato.

O modelo roda localmente no [Ollama](https://ollama.com): **Qwen3** (`qwen3:8b`), acessado pela API compatível com a OpenAI. Não é preciso chave de API.

## Conteúdo

Cada script é uma etapa do desenvolvimento do app:

| # | Script | O que acrescenta |
| --- | --- | --- |
| 01 | [`01_hello_world.py`](01_hello_world.py) | Primeiro app: título, `st.chat_message` e `st.chat_input` |
| 02 | [`02_session_state.py`](02_session_state.py) | `st.session_state` para guardar estado entre as re-execuções do script |
| 03 | [`03_chatbot.py`](03_chatbot.py) | Chatbot com histórico de mensagens, mensagem de sistema e resposta em streaming |
| 04 | [`04_interview_setup.py`](04_interview_setup.py) | Formulário do candidato (nome, experiência, habilidades, nível, cargo e empresa) usado no prompt do recrutador |
| 05 | [`05_interview_stages.py`](05_interview_stages.py) | Etapas: configuração → entrevista, controladas pelo `session_state` |
| — | [**`app.py`**](app.py) | **Versão final:** limite de 5 respostas, botão de feedback com nota de 1 a 10 e reinício da entrevista |

## Como rodar

### 1. Instalar o Ollama e baixar o modelo

```bash
brew install ollama
brew services start ollama
ollama pull qwen3:8b
```

### 2. Criar o ambiente e rodar o app

```bash
conda create --name llm_prototype_env python=3.11
conda activate llm_prototype_env
pip install -r requirements.txt

streamlit run app.py
```

Qualquer etapa pode ser aberta do mesmo jeito, por exemplo: `streamlit run 03_chatbot.py`.

## Observações

- **Cliente:** `OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")`. O Ollama ignora o valor da chave, mas a biblioteca exige um.
- **`reasoning_effort="none"`:** desliga o modo de raciocínio do Qwen3 e deixa as respostas mais rápidas.

## Créditos

O protótipo acompanha o módulo de LLM Engineering do *The AI Engineer Course* da 365 Data Science.
