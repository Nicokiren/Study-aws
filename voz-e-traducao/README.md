# Transcribe, Polly e Translate – Voz e idiomas

Três serviços de IA prontos que se combinam facilmente.

| Serviço | Converte | Exemplo de uso |
|---------|----------|----------------|
| **Transcribe** | Fala → texto | Legendas, atas de reunião, call center |
| **Polly** | Texto → fala | Assistentes, leitura de artigos, URA |
| **Translate** | Texto → outro idioma | Sites e atendimento multilíngues |

Pipeline típico: áudio no S3 → Transcribe → Translate → Polly (dublagem automática).

## Exemplo

```python
import boto3

traduz = boto3.client("translate")
t = traduz.translate_text(Text="Bom dia!", SourceLanguageCode="pt", TargetLanguageCode="en")["TranslatedText"]

polly = boto3.client("polly")
audio = polly.synthesize_speech(Text=t, OutputFormat="mp3", VoiceId="Joanna")["AudioStream"].read()
open("saida.mp3", "wb").write(audio)
```
Transcribe é assíncrono: `start_transcription_job` e depois consulte o status.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Um arquivo de áudio no [S3](../s3/) para a transcrição

**Rodar**

```bash
aws translate translate-text --source-language-code pt --target-language-code en \
  --text 'Olá, mundo' --query TranslatedText
aws polly synthesize-speech --voice-id Camila --engine neural --language-code pt-BR \
  --output-format mp3 --text 'Olá, tudo bem?' fala.mp3
aws transcribe start-transcription-job --transcription-job-name estudo-job \
  --language-code pt-BR --media MediaFileUri=s3://SEU-BUCKET/audio.mp3
```

**Validar o resultado**

```bash
# Tradução impressa no terminal; toque o fala.mp3
aws transcribe get-transcription-job --transcription-job-name estudo-job \
  --query TranscriptionJob.TranscriptionJobStatus
```

**Limpar os recursos**

```bash
aws transcribe delete-transcription-job --transcription-job-name estudo-job
rm fala.mp3
```
