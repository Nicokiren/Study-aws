# ELB – Elastic Load Balancing

O ELB distribui o tráfego entre vários destinos (EC2, containers, IPs, Lambda) em várias AZs,
verificando a saúde de cada um e enviando requisições só aos saudáveis.

## Tipos

| Tipo | Camada | Uso |
|------|--------|-----|
| **ALB** (Application) | 7 (HTTP/HTTPS) | Roteamento por caminho/host, WebSocket, gRPC, autenticação Cognito, WAF |
| **NLB** (Network) | 4 (TCP/UDP/TLS) | Altíssimo desempenho, IP estático, baixa latência |
| **GWLB** (Gateway) | 3 | Appliances de segurança de terceiros (firewalls) |

## Conceitos do ALB

- **Listener**: porta/protocolo que escuta (80, 443).
- **Rule**: condição (`/api/*`, cabeçalho) e ação (encaminhar, redirecionar, resposta fixa).
- **Target group**: conjunto de destinos com **health check**.
- **Certificado TLS** gratuito pelo ACM; **sticky sessions** opcionais.

## Exemplo

[`template.yaml`](template.yaml) cria um ALB com listener HTTP e target group.
Informe duas subnets públicas (de AZs diferentes) e o security group.
