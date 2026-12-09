# Study-aws

Repositório de estudos sobre os serviços mais usados da AWS (Amazon Web Services).
Cada pasta contém uma explicação em português e um exemplo simples para praticar.

## Estrutura

| Pasta | Serviço | Para que serve |
|-------|---------|----------------|
| [iam](iam/) | IAM | Usuários, papéis (roles) e permissões |
| [s3](s3/) | S3 | Armazenamento de arquivos (objetos) |
| [lambda](lambda/) | Lambda | Executar código sem gerenciar servidores |
| [api-gateway](api-gateway/) | API Gateway | Criar APIs HTTP/REST na frente de serviços |
| [dynamodb](dynamodb/) | DynamoDB | Banco de dados NoSQL gerenciado |
| [cognito](cognito/) | Cognito | Cadastro, login e autenticação de usuários |
| [sqs](sqs/) | SQS | Filas de mensagens |
| [sns](sns/) | SNS | Notificações e publish/subscribe |
| [cloudwatch](cloudwatch/) | CloudWatch | Logs, métricas e alarmes |
| [ec2](ec2/) | EC2 | Máquinas virtuais na nuvem |
| [vpc](vpc/) | VPC | Rede privada virtual |
| [route53](route53/) | Route 53 | DNS e roteamento de tráfego |
| [cloudfront](cloudfront/) | CloudFront | CDN e entrega de conteúdo |
| [elb](elb/) | ELB | Balanceadores de carga |
| [auto-scaling](auto-scaling/) | Auto Scaling | Escalar instâncias automaticamente |
| [ebs](ebs/) | EBS | Discos para EC2 |
| [efs](efs/) | EFS | Sistema de arquivos compartilhado |
| [backup](backup/) | AWS Backup | Backups centralizados |
| [rds](rds/) | RDS | Banco relacional gerenciado |
| [aurora](aurora/) | Aurora | Banco relacional de alto desempenho |
| [elasticache](elasticache/) | ElastiCache | Cache em memória (Redis/Memcached) |
| [ecr](ecr/) | ECR | Registro de imagens Docker |
| [ecs](ecs/) | ECS/Fargate | Containers gerenciados |
| [eks](eks/) | EKS | Kubernetes gerenciado |
| [elastic-beanstalk](elastic-beanstalk/) | Elastic Beanstalk | Publicar apps sem montar infraestrutura |
| [batch](batch/) | Batch | Processamento em lote |
| [step-functions](step-functions/) | Step Functions | Orquestração de workflows |
| [eventbridge](eventbridge/) | EventBridge | Barramento de eventos e agendamentos |
| [kinesis](kinesis/) | Kinesis | Dados em streaming |
| [glue](glue/) | Glue | ETL e catálogo de dados |
| [athena](athena/) | Athena | SQL direto no S3 |
| [redshift](redshift/) | Redshift | Data warehouse |
| [kms](kms/) | KMS | Chaves de criptografia |
| [ssm](ssm/) | Systems Manager | Parâmetros, sessões e operação |
| [waf](waf/) | WAF | Firewall de aplicações web |
| [shield](shield/) | Shield | Proteção contra DDoS |
| [guardduty](guardduty/) | GuardDuty | Detecção de ameaças |
| [cloudtrail](cloudtrail/) | CloudTrail | Auditoria de chamadas de API |
| [config](config/) | Config | Conformidade e histórico de configuração |
| [organizations](organizations/) | Organizations | Várias contas e SCPs |
| [cloudformation](cloudformation/) | CloudFormation | Infraestrutura como código |
| [cdk](cdk/) | CDK | Infraestrutura com linguagens de programação |
| [ses](ses/) | SES | Envio de e-mails |
| [appsync](appsync/) | AppSync | APIs GraphQL |
| [amplify](amplify/) | Amplify | Hospedagem e apps full-stack |
| [bedrock](bedrock/) | Bedrock | IA generativa |
| [sagemaker](sagemaker/) | SageMaker | Machine learning |
| [rekognition](rekognition/) | Rekognition | Análise de imagens e vídeos |
| [identity-center](identity-center/) | IAM Identity Center | Login único (SSO) para contas AWS |
| [acm](acm/) | ACM | Certificados TLS gratuitos |
| [xray](xray/) | X-Ray | Rastreamento de requisições entre serviços |
| [app-runner](app-runner/) | App Runner | Apps em container sem infraestrutura |
| [lightsail](lightsail/) | Lightsail | Servidores com preço fixo |
| [dms](dms/) | DMS | Migração de bancos de dados |
| [textract](textract/) | Textract | Extração de texto de documentos |
| [comprehend](comprehend/) | Comprehend | Análise de texto (NLP) |
| [voz-e-traducao](voz-e-traducao/) | Transcribe, Polly, Translate | Voz e tradução |
| [codebuild](codebuild/) | CodeBuild | Build e testes gerenciados |
| [codepipeline](codepipeline/) | CodePipeline | Pipeline de entrega contínua |
| [codedeploy](codedeploy/) | CodeDeploy | Deploys com rollback e blue/green |
| [transit-gateway](transit-gateway/) | Transit Gateway | Hub para conectar várias redes |
| [privatelink](privatelink/) | PrivateLink / Endpoints | Acesso privado a serviços |
| [direct-connect](direct-connect/) | Direct Connect e VPN | Ligar o data center à AWS |
| [emr](emr/) | EMR | Big data com Spark e Hadoop |
| [opensearch](opensearch/) | OpenSearch | Busca e análise de logs |
| [quicksight](quicksight/) | QuickSight | Dashboards de BI |
| [iot-core](iot-core/) | IoT Core | Dispositivos conectados (MQTT) |
| [datasync](datasync/) | DataSync | Transferência de dados em massa |
| [transfer-family](transfer-family/) | Transfer Family | SFTP/FTPS gerenciado |
| [aws-cli](aws-cli/) | AWS CLI | Controlar a AWS pelo terminal |
| [well-architected](well-architected/) | Well-Architected | Os 6 pilares de boas práticas |
| [clientes](clientes/) | Next.js, Expo e Maestro | Front-ends web/mobile e testes end-to-end |

## Ordem sugerida de estudo

1. **IAM** – tudo na AWS depende de permissões, então comece por aqui.
2. **S3** – o serviço mais simples para começar a usar na prática.
3. **Lambda** – a base da arquitetura serverless.
4. **API Gateway** – expõe as funções Lambda como uma API.
5. **DynamoDB** – onde a API guarda os dados.
6. **Cognito** – protege a API com login de usuários.
7. **SQS e SNS** – comunicação assíncrona entre serviços.
8. **CloudWatch** – observabilidade de tudo o que foi criado.
9. **EC2** – servidores tradicionais, para comparar com o modelo serverless.
10. **VPC, Route 53, CloudFront, ELB e Auto Scaling** – rede e entrega de aplicações.
11. **RDS, Aurora e ElastiCache** – bancos relacionais e cache.
12. **ECR, ECS, EKS e Beanstalk** – containers e plataformas de aplicação.
13. **Step Functions, EventBridge e Kinesis** – orquestração, eventos e streaming.
14. **Glue, Athena e Redshift** – dados e análises.
15. **KMS, SSM, WAF, Shield, GuardDuty, CloudTrail, Config e Organizations** – segurança e governança.
16. **CloudFormation e CDK** – infraestrutura como código.
17. **Bedrock, SageMaker e Rekognition** – IA e machine learning.

## Síncrono x assíncrono

Entender essa diferença ajuda a escolher o serviço certo e a desenhar arquiteturas resilientes.

| | **Síncrono** | **Assíncrono** |
|---|---|---|
| Como funciona | Quem chama **espera a resposta** | Quem chama **envia e segue em frente**; o resultado vem depois (ou nunca é necessário) |
| Analogia | Ligação telefônica | Mensagem no WhatsApp ou carta |
| Acoplamento | Forte: o destino precisa estar no ar agora | Fraco: a mensagem espera na fila |
| Falhas | O erro volta direto ao chamador | Precisa de *retry*, DLQ e monitoramento |
| Latência para o usuário | Inclui todo o processamento | Resposta imediata ("recebemos seu pedido") |
| Picos de carga | Podem derrubar o destino | A fila absorve e o consumidor processa no seu ritmo |
| Ideal para | Consultas, login, "preciso do resultado agora" | E-mails, relatórios, pagamentos, integrações, processamento pesado |

### Onde cada serviço se encaixa

| Serviço | Modelo | Observação |
|---------|--------|------------|
| API Gateway + Lambda | **Síncrono** | O cliente espera a resposta HTTP |
| ELB + EC2/ECS/EKS | **Síncrono** | Requisição e resposta HTTP |
| RDS, Aurora, DynamoDB, ElastiCache | **Síncrono** | Consulta e resposta na hora |
| AppSync (query/mutation) | **Síncrono** | Subscriptions funcionam por eventos em tempo real |
| Lambda (`RequestResponse`) | **Síncrono** | Chamador espera o retorno |
| Lambda (`Event`), S3 events | **Assíncrono** | A Lambda roda sem que o chamador espere |
| SQS | **Assíncrono** | Fila: um consumidor por mensagem |
| SNS | **Assíncrono** | Pub/sub: uma mensagem para vários assinantes |
| EventBridge | **Assíncrono** | Eventos roteados por regras |
| Kinesis | **Assíncrono** | Fluxo contínuo, vários consumidores, reprocessável |
| Step Functions | **Ambos** | *Standard* é assíncrono; *Express* pode ser síncrono |
| SES | **Assíncrono** | O e-mail é aceito e entregue depois |
| Batch, Glue | **Assíncrono** | Jobs longos que você acompanha pelo status |

### Padrão comum: resposta rápida + trabalho em segundo plano

```
Cliente → API Gateway → Lambda (valida e responde 202) → SQS → Lambda/ECS (processa) → DynamoDB
```

O usuário recebe a confirmação em milissegundos e o processamento pesado acontece de forma assíncrona.

### Quando usar fila, tópico, evento ou stream

| Serviço | Pense nele como | Escolha quando |
|---------|-----------------|----------------|
| **SQS** | Caixa de entrada de tarefas | Uma tarefa deve ser processada **uma vez** por um consumidor |
| **SNS** | Alto-falante | A mesma notificação deve chegar a **vários** destinos (fan-out) |
| **EventBridge** | Central de roteamento por regras | Reagir a eventos da AWS/SaaS, filtrar por conteúdo e agendar |
| **Kinesis** | Fita de vídeo que pode ser rebobinada | Alto volume contínuo, ordem por chave e vários leitores |

## Diferenças entre os serviços de cada grupo

### 1. Rede e entrega de aplicações

| Serviço | Função | Diferença principal |
|---------|--------|---------------------|
| **VPC** | Rede privada | Define IPs, subnets e rotas onde tudo roda |
| **Route 53** | DNS | Traduz nomes em endereços e faz failover por região |
| **CloudFront** | CDN | Cache na borda, perto do usuário (conteúdo, não nome) |
| **ELB** | Balanceador | Distribui tráfego entre instâncias **dentro** das AZs |
| **Auto Scaling** | Escala | Cria/remove instâncias conforme a carga |

Ordem do tráfego: usuário → Route 53 → CloudFront → ELB → instâncias (Auto Scaling) dentro da VPC.

### 2. Bancos relacionais e cache

| Serviço | Tipo | Quando usar |
|---------|------|-------------|
| **RDS** | SQL gerenciado (MySQL, PostgreSQL...) | Aplicações tradicionais, custo menor |
| **Aurora** | SQL compatível, 6 cópias em 3 AZs | Mais desempenho, réplicas e failover rápido |
| **ElastiCache** | Cache em memória | Reduzir leituras no banco, sessões, rankings |

Cache **não substitui** o banco: ele guarda cópias temporárias para respostas em microssegundos.

### 3. Containers e plataformas de aplicação

| Serviço | Função | Você gerencia |
|---------|--------|---------------|
| **ECR** | Guarda imagens Docker | Só as imagens |
| **ECS** (Fargate/EC2) | Orquestra containers, modelo AWS | Tasks e services |
| **EKS** | Kubernetes gerenciado | Manifests e cluster Kubernetes |
| **Elastic Beanstalk** | Publica o código sem montar infra | Só o código |
| **Lambda** (para comparar) | Função sob demanda | Só o código, sem servidor |

### 4. Orquestração, eventos e streaming

| Serviço | Papel | Modelo |
|---------|-------|--------|
| **Step Functions** | **Orquestra**: define a ordem das etapas | Fluxo com estado, retries e decisões |
| **EventBridge** | **Reage**: roteia eventos por regras | Assíncrono, desacoplado |
| **Kinesis** | **Transporta fluxos** contínuos de dados | Assíncrono, retenção e replay |

Orquestração (Step Functions) conhece o fluxo inteiro; coreografia (EventBridge) deixa cada serviço reagir ao evento sozinho.

### 5. Dados e análises

| Serviço | Função | Quando usar |
|---------|--------|-------------|
| **Glue** | ETL e catálogo (prepara dados) | Transformar CSV em Parquet, catalogar tabelas |
| **Athena** | SQL direto no S3, sem servidor | Consultas ocasionais, pague por dados lidos |
| **Redshift** | Data warehouse | Muitas consultas pesadas e usuários simultâneos |

Fluxo comum: dados brutos no S3 → Glue transforma → Athena ou Redshift analisam.

### 6. Segurança e governança

| Serviço | Pergunta que responde |
|---------|-----------------------|
| **IAM** | Quem pode fazer o quê? |
| **KMS** | Como proteger os dados com criptografia? |
| **SSM** | Como guardar configurações e operar as instâncias? |
| **WAF** | Como bloquear requisições HTTP maliciosas? |
| **Shield** | Como resistir a ataques DDoS? |
| **GuardDuty** | Há alguma atividade suspeita agora? |
| **CloudTrail** | Quem executou cada chamada de API? |
| **Config** | Os recursos seguem as regras? Como estavam antes? |
| **Organizations** | Como separar e limitar várias contas? |

Prevenir (IAM, KMS, WAF, Shield) → Detectar (GuardDuty) → Auditar (CloudTrail, Config).

### 7. Infraestrutura como código

| Serviço | Como você descreve a infraestrutura |
|---------|-------------------------------------|
| **CloudFormation** | Templates YAML/JSON declarativos |
| **CDK** | Código (Python, TypeScript...) que gera o CloudFormation |

### 8. IA e machine learning

| Serviço | Você precisa de... | Uso |
|---------|-------------------|-----|
| **Bedrock** | Nenhum treino | Modelos generativos prontos por API |
| **Rekognition** | Nenhum treino | Análise pronta de imagens e vídeos |
| **SageMaker** | Dados e treino próprios | Criar, treinar e publicar seus modelos |

Do mais simples ao mais flexível: Rekognition/Bedrock (prontos) → SageMaker (modelo próprio).

## Pré-requisitos

- Uma conta AWS (o [Free Tier](https://aws.amazon.com/free/) cobre quase todos os exemplos).
- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) instalada e configurada:

```bash
aws configure
# AWS Access Key ID: ...
# AWS Secret Access Key: ...
# Default region name: us-east-1
```

- Para os exemplos em CloudFormation, basta a AWS CLI.
- Para os exemplos em Python, Python 3.12+ e `pip install boto3`.

## Como fazer o deploy dos exemplos (CloudFormation)

A maioria das pastas tem um arquivo `template.yaml`. Para criar os recursos:

```bash
aws cloudformation deploy \
  --template-file s3/template.yaml \
  --stack-name estudo-s3 \
  --capabilities CAPABILITY_NAMED_IAM
```

Para apagar tudo depois (e evitar custos):

```bash
aws cloudformation delete-stack --stack-name estudo-s3
```

## Dicas para não gastar dinheiro

- Sempre apague as stacks depois de estudar.
- Crie um **alarme de cobrança** (Billing Alarm) no CloudWatch logo no início.
- Use a região `us-east-1`, que costuma ter todos os serviços disponíveis.
- Desligue instâncias EC2 que não estiver usando.
