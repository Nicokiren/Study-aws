# CodeDeploy – Deploys automatizados

Publica novas versões em **EC2, on-premises, ECS e Lambda** com controle de risco.

## Estratégias

| Estratégia | Como funciona |
|------------|---------------|
| **In-place** | Atualiza as instâncias existentes aos poucos (EC2) |
| **Blue/Green** | Sobe um ambiente novo, troca o tráfego e mantém o antigo para rollback |
| **Canary** | Envia, por exemplo, 10% do tráfego e o resto depois de alguns minutos |
| **Linear** | Aumenta o tráfego em passos iguais (10% a cada 5 min) |

## `appspec.yml` (EC2)

```yaml
version: 0.0
os: linux
files:
  - source: /
    destination: /var/www/app
hooks:
  AfterInstall:
    - location: scripts/reiniciar.sh
  ValidateService:
    - location: scripts/health.sh
```
Em falha, o **rollback automático** restaura a versão anterior.
