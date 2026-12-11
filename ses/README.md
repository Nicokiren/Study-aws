# SES – Simple Email Service

O SES envia e recebe **e-mails** em escala: transacionais (confirmações, recibos), marketing e notificações.
Custa cerca de US$ 0,10 por mil e-mails.

## Conceitos

- **Identidade verificada**: e-mail ou domínio autorizado a enviar. Para domínios, configure **DKIM, SPF e DMARC**
  no DNS ([route53](../route53/)) para evitar spam.
- **Sandbox**: contas novas só enviam para endereços verificados e com limite baixo; peça a saída (*production access*).
- **Configuration set**: acompanha envios, bounces, reclamações e cliques (via CloudWatch, SNS ou EventBridge).
- **Suppression list**: evita reenviar para endereços que deram bounce.
- **Templates**: e-mails com variáveis (`{{nome}}`).
- Envio por **API** (`SendEmail`) ou **SMTP**.

## SES x SNS

SNS manda notificações simples (e-mail em texto para quem assinou). SES serve para e-mails de aplicação, com HTML e remetente próprio.

## Exemplo

[`exemplo.py`](exemplo.py) envia um e-mail com boto3 (remetente e destinatário precisam estar verificados no sandbox).

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e boto3 (`pip install boto3`)
- Remetente verificado: `aws sesv2 create-email-identity --email-identity voce@seudominio.com` e clique no link recebido
- Em *sandbox*, o destinatário também precisa ser verificado

**Rodar**

```bash
# Troque remetente e destinatário em exemplo.py
python ses/exemplo.py
```

**Validar o resultado**

```bash
aws sesv2 get-email-identity --email-identity voce@seudominio.com --query VerifiedForSendingStatus
aws sesv2 get-account --query SendQuota
# Confira a caixa de entrada (e o spam)
```

**Limpar os recursos**

```bash
aws sesv2 delete-email-identity --email-identity voce@seudominio.com
```
