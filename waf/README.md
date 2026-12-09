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
