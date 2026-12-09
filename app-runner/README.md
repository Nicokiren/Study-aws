# App Runner

Publica **aplicações web em container ou código-fonte** com o mínimo de configuração: a AWS faz build, deploy, HTTPS, balanceamento e escala (inclusive para zero requisições).

## Quando usar

| Opção | Ideal para |
|-------|-----------|
| **App Runner** | APIs e sites simples, equipe pequena, sem infraestrutura para gerenciar |
| **ECS/Fargate** | Mais controle de rede, vários containers por tarefa |
| **EKS** | Quem já usa Kubernetes |
| **Lambda** | Código orientado a eventos |

## Como funciona

1. Aponte para uma imagem do [ECR](../ecr/) ou para um repositório GitHub.
2. Defina CPU, memória e a porta.
3. Receba uma URL HTTPS pronta e deploy automático a cada novo commit/imagem.
