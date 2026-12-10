# ACM – AWS Certificate Manager

Emite e renova **certificados TLS/SSL gratuitos** para HTTPS em ELB, CloudFront, API Gateway e outros serviços integrados.

## Conceitos

- **Validação por DNS**: cria um registro CNAME no Route 53; é a opção recomendada e permite **renovação automática**.
- **Validação por e-mail**: manual e menos prática.
- Certificados públicos do ACM **não podem ser exportados**: só funcionam nos serviços AWS integrados.
- Para CloudFront, o certificado precisa estar na região **us-east-1**.

## Exemplo

[`template.yaml`](template.yaml) solicita um certificado validado por DNS.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Um domínio seu, de preferência com zona hospedada no [Route 53](../route53/)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://acm/template.yaml
aws cloudformation deploy --template-file acm/template.yaml \
  --stack-name estudo-acm \
  --parameter-overrides Dominio=app.seudominio.com ZonaId=ZXXXXXXXXXXXX
```

**Validar o resultado**

```bash
aws acm list-certificates
aws acm describe-certificate --certificate-arn ARN_DO_CERTIFICADO --query Certificate.Status
```

O certificado fica `PENDING_VALIDATION` até o registro CNAME de validação existir no DNS; com a zona no Route 53 (parâmetro `ZonaId`) isso é automático e o status vira `ISSUED`.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-acm
aws cloudformation wait stack-delete-complete --stack-name estudo-acm
```
