# Shield – Proteção contra DDoS

O Shield protege contra ataques de **negação de serviço distribuída (DDoS)**.

| Nível | Custo | Proteção |
|-------|-------|----------|
| **Shield Standard** | Gratuito, automático em todas as contas | Ataques comuns nas camadas 3 e 4 (SYN flood, UDP reflection) |
| **Shield Advanced** | ~US$ 3.000/mês por organização | Detecção avançada, equipe de resposta (SRT), proteção de custos e integração com WAF |

## Recursos protegidos

CloudFront, Route 53, Global Accelerator, ALB/CLB, Elastic IPs (EC2/NLB).

## Boa arquitetura contra DDoS

1. CloudFront + Route 53 na frente (absorvem tráfego na borda).
2. WAF com rate limit para ataques de camada 7 (veja [waf](../waf/)).
3. Auto Scaling para absorver picos legítimos.
4. Esconda a origem: aceite tráfego só do CloudFront.

Não há template: o Standard já vem ativo, e o Advanced é contratado no console
(Shield > Subscribe), então raramente entra em estudos práticos.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- O Shield **Standard** já vem ativo de graça. O **Advanced** tem custo mensal alto: não ative para estudo

**Rodar**

```bash
aws shield get-subscription-state
```

**Validar o resultado**

```bash
aws shield list-protections   # vazio no plano Standard
aws shield describe-subscription   # só funciona se houver assinatura Advanced
```

**Limpar os recursos**

```bash
# Nada a apagar no plano Standard.
```
