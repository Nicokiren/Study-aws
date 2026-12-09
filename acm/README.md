# ACM – AWS Certificate Manager

Emite e renova **certificados TLS/SSL gratuitos** para HTTPS em ELB, CloudFront, API Gateway e outros serviços integrados.

## Conceitos

- **Validação por DNS**: cria um registro CNAME no Route 53; é a opção recomendada e permite **renovação automática**.
- **Validação por e-mail**: manual e menos prática.
- Certificados públicos do ACM **não podem ser exportados**: só funcionam nos serviços AWS integrados.
- Para CloudFront, o certificado precisa estar na região **us-east-1**.

## Exemplo

[`template.yaml`](template.yaml) solicita um certificado validado por DNS.
