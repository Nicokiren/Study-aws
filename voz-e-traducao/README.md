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
