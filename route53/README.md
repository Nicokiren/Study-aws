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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://route53/template.yaml
aws cloudformation deploy --template-file route53/template.yaml \
  --stack-name estudo-route53 \
  --parameter-overrides Dominio=estudo.seudominio.com
```

**Validar o resultado**

```bash
aws cloudformation describe-stacks --stack-name estudo-route53 --query "Stacks[0].Outputs[?OutputKey=='ServidoresDeNome'].OutputValue" --output text
aws route53 list-hosted-zones
dig NS estudo.seudominio.com
```

A resolução só funciona de verdade se o domínio for seu e o registrador apontar para os servidores de nome acima. Zonas hospedadas cobram ~US$ 0,50/mês.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-route53
aws cloudformation wait stack-delete-complete --stack-name estudo-route53
```
