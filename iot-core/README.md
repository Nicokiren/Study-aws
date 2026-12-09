# IoT Core – Dispositivos conectados

Conecta dispositivos (sensores, câmeras, máquinas) à nuvem de forma segura usando **MQTT**.

## Conceitos

- **Thing**: representação do dispositivo. **Certificado X.509** identifica e autentica cada um.
- **Policy**: permissões do dispositivo (tópicos que pode publicar/assinar).
- **Message broker**: recebe mensagens por tópicos (`casa/sala/temperatura`).
- **Rules engine**: filtra com SQL e envia para Lambda, DynamoDB, S3, Kinesis, SNS...
- **Device Shadow**: estado desejado e reportado do dispositivo, mesmo offline.

## Regra de exemplo

```sql
SELECT temperatura, timestamp() AS hora
FROM 'casa/+/temperatura'
WHERE temperatura > 30
```
A mensagem é **assíncrona** e leve, adequada a redes instáveis.
