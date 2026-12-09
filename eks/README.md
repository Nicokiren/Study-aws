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
