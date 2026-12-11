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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma instância [EC2](../ec2/) com o agente CodeDeploy e a tag do grupo de implantação
- Um bucket S3 para os pacotes e `appspec.yml` + scripts na raiz do pacote

**Rodar**

```bash
aws deploy create-application --application-name estudo-app
aws deploy push --application-name estudo-app --s3-location s3://SEU-BUCKET/app.zip --source .
aws deploy create-deployment --application-name estudo-app \
  --deployment-group-name estudo-grupo \
  --s3-location bucket=SEU-BUCKET,key=app.zip,bundleType=zip
```

**Validar o resultado**

```bash
aws deploy get-deployment --deployment-id ID --query deploymentInfo.status
curl http://IP_DA_INSTANCIA/   # versão nova no ar
```

**Limpar os recursos**

```bash
aws deploy delete-application --application-name estudo-app
```
