# EKS – Elastic Kubernetes Service

O EKS é o **Kubernetes gerenciado** da AWS. A AWS opera o *control plane* (API server, etcd) em alta
disponibilidade e você cuida das aplicações e dos nós de trabalho.

## Modelos de nós

| Modelo | Quem gerencia os servidores |
|--------|-----------------------------|
| **Managed node groups** | Instâncias EC2 criadas e atualizadas pela AWS |
| **Fargate** | Sem nós: cada pod roda isolado e serverless |
| **Self-managed** | Você mesmo (mais controle e mais trabalho) |
| **EKS Auto Mode** | A AWS gerencia nós, rede e storage automaticamente |

## Conceitos do Kubernetes

- **Pod**: menor unidade (um ou mais containers). **Deployment**: mantém N réplicas.
- **Service**: endereço estável para os pods. **Ingress**: expõe HTTP via ALB.
- **IRSA / Pod Identity**: dá permissões IAM a pods específicos, sem chaves.

## ECS x EKS

ECS é mais simples e integrado à AWS. EKS vale a pena se você já usa Kubernetes ou quer portabilidade.
O control plane do EKS custa ~US$ 0,10/hora, então apague após estudar.

## Exemplo

[`exemplo.md`](exemplo.md) mostra como criar um cluster com `eksctl` e publicar um deployment.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- `eksctl` e `kubectl` instalados
- Cluster demora ~15 min e **cobra por hora** (plano de controle + nós)

**Rodar**

```bash
# Comandos completos em exemplo.md
eksctl create cluster --name estudo-eks --region us-east-1 \
  --nodegroup-name nos --node-type t3.small --nodes 2
```

**Validar o resultado**

```bash
kubectl get nodes
kubectl create deployment nginx --image=nginx && kubectl get pods
```

**Limpar os recursos**

```bash
eksctl delete cluster --name estudo-eks --region us-east-1
```
