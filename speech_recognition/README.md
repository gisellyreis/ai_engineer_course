# Módulo: Reconhecimento de Fala

Notebook do módulo de **Speech Recognition** do *The AI Engineer Course* (365 Data Science): análise de áudio, transcrição automática com a Google Web Speech API e o Whisper, avaliação por WER e CER e síntese de voz.

## Conteúdo

O [notebook](notebooks/speech_recognition.ipynb) segue as aulas práticas do módulo, uma seção por aula:

| Seção | Tema |
| --- | --- |
| Loading and Visualizing an Audio File | Leitura do áudio com librosa e forma de onda |
| Transcribing Audio with Google Web Speech API | Transcrição com `SpeechRecognition` e cálculo de WER e CER contra a transcrição de referência |
| Background Noise and Spectrograms | Espectrograma (STFT), filtro de pré-ênfase e efeito na transcrição |
| Transcribing Audio with OpenAI's Whisper | Transcrição local com o modelo `base` do Whisper e detecção de idioma |
| Transcribing Multiple Audio Files from a Directory | Transcrição em lote das 8 faixas de `data/Recordings` |
| Saving Audio Transcriptions to CSV | Exportação para [`outputs/transcriptions.csv`](outputs/transcriptions.csv) |
| Text-to-Speech | Geração de áudio a partir de texto com gTTS |

### Resultados

| Abordagem | WER | CER |
| --- | --- | --- |
| Google Web Speech API | 0,339 | 0,080 |
| Google Web Speech API + pré-ênfase | 0,339 | 0,086 |
| Whisper (`base`) | **0,220** | **0,047** |

O Whisper, rodando localmente, errou cerca de um terço a menos palavras que a API do Google no mesmo áudio.

## Estrutura

```text
speech_recognition/
├── notebooks/         # notebook do módulo
├── data/              # áudios de entrada e transcrição de referência
│   └── Recordings/    # faixas usadas na transcrição em lote
├── outputs/           # arquivos gerados pelo notebook (áudio filtrado, CSV, MP3)
└── requirements.txt   # versões dos pacotes
```

## Como configurar o ambiente

O Whisper precisa do **ffmpeg** instalado no sistema:

```bash
brew install ffmpeg
```

Depois crie o ambiente conda:

```bash
conda create --name speech_env python=3.9
conda activate speech_env
pip install -r requirements.txt
python -m ipykernel install --user --name=speech_env
```

Abra o Jupyter **a partir da pasta `notebooks/`**, porque o notebook lê os áudios de `../data/` e grava os resultados em `../outputs/`. Escolha o kernel `speech_env`.

A Google Web Speech API e o gTTS precisam de conexão com a internet. O Whisper roda localmente e baixa o modelo `base` (~140 MB) na primeira execução.

## Créditos

As aulas e os áudios acompanham o módulo de Speech Recognition do *The AI Engineer Course* da 365 Data Science.
