# Route 53 – DNS

O Route 53 é o serviço de **DNS** da AWS: traduz nomes (`meusite.com`) em endereços IP ou recursos AWS.
Também permite registrar domínios e fazer **health checks**.

## Conceitos

- **Hosted zone**: contêiner de registros de um domínio (pública ou privada, dentro de uma VPC).
- **Registro (record)**: `A` (IPv4), `AAAA` (IPv6), `CNAME` (alias de nome), `MX` (e-mail), `TXT`.
- **Alias**: registro especial da AWS que aponta para CloudFront, ALB, S3 etc. (gratuito e funciona no domínio raiz).
- **Health check**: monitora um endpoint e remove do DNS o que estiver fora do ar.

## Políticas de roteamento

| Política | Uso |
|----------|-----|
| Simple | Um único destino |
| Weighted | Divide tráfego por pesos (ex.: 90/10 em canary) |
| Latency | Envia para a região com menor latência |
| Failover | Principal + reserva (ativo/passivo) |
| Geolocation | Roteia por país/continente do usuário |

## Exemplo

[`template.yaml`](template.yaml) cria uma hosted zone e um registro `A` simples.
Usa `example.com` como domínio de teste; troque por um seu.

```bash
aws cloudformation deploy --template-file route53/template.yaml --stack-name estudo-route53
```
