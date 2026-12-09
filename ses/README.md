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
