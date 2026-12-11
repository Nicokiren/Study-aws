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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma 'coisa' (Thing) com certificado, ou use o cliente de teste MQTT do console

**Rodar**

```bash
aws iot describe-endpoint --endpoint-type iot:Data-ATS
# Console: *IoT Core > MQTT test client* -> assine o tópico `estudo/#`
aws iot-data publish --topic estudo/teste --cli-binary-format raw-in-base64-out \
  --payload '{"temperatura":22}'
```

**Validar o resultado**

```bash
# A mensagem deve aparecer no cliente MQTT do console
aws iot list-things
```

**Limpar os recursos**

```bash
aws iot delete-thing --thing-name NOME_DA_COISA
```
