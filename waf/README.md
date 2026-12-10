# WAF – Web Application Firewall

O WAF filtra requisições HTTP(S) **na camada 7** antes de chegarem à aplicação. Pode ser associado a
CloudFront, ALB, API Gateway, AppSync e Cognito.

## Conceitos

- **Web ACL**: conjunto de regras avaliadas em ordem de prioridade; ação padrão `Allow` ou `Block`.
- **Regra**: condição + ação (`Allow`, `Block`, `Count`, `CAPTCHA`).
- **Managed rule groups**: regras prontas da AWS (OWASP Top 10, SQL injection, XSS, IPs maliciosos).
- **Rate-based rule**: bloqueia IPs que passam de N requisições em 5 minutos (mitiga força bruta e abuso).
- **IP set / Regex set**: listas reutilizáveis.

Dica: comece com `Count` para ver o que seria bloqueado e só depois troque para `Block`.

## Exemplo

[`template.yaml`](template.yaml) cria uma Web ACL regional com regras gerenciadas e limite de taxa.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://waf/template.yaml
aws cloudformation deploy --template-file waf/template.yaml \
  --stack-name estudo-waf
```

**Validar o resultado**

```bash
aws wafv2 list-web-acls --scope REGIONAL
# ou --scope CLOUDFRONT (nesse caso use --region us-east-1)
# Associe a um ALB e teste um padrão suspeito:
aws wafv2 associate-web-acl --web-acl-arn ARN_DA_ACL --resource-arn ARN_DO_ALB
curl -i "http://DNS_DO_ALB/?q=<script>alert(1)</script>"   # 403 esperado
```

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-waf
aws cloudformation wait stack-delete-complete --stack-name estudo-waf
```
