# SNS – Simple Notification Service

O SNS implementa o padrão **publish/subscribe (pub/sub)**: um publicador envia
uma mensagem para um **tópico** e o SNS entrega uma cópia para **todos os inscritos**.

## Conceitos principais

- **Tópico (topic)**: o canal onde as mensagens são publicadas.
- **Inscrição (subscription)**: quem recebe as mensagens do tópico. Pode ser:
  - Fila **SQS**
  - Função **Lambda**
  - **E-mail** ou **SMS**
  - Endpoint **HTTP/HTTPS**
- **Filtro de mensagens**: cada inscrito pode receber só as mensagens
  cujos atributos combinam com um filtro.

## SNS x SQS

| | SNS | SQS |
|-|-----|-----|
| Modelo | Push (empurra para os inscritos) | Pull (consumidor busca) |
| Destinatários | Muitos | Um consumidor por mensagem |
| Guarda mensagens? | Não | Sim, até 14 dias |

## Padrão fan-out (SNS + SQS)

O uso mais comum é combinar os dois: um tópico SNS distribui o evento para
várias filas SQS, e cada sistema processa no seu ritmo.

```
                 ┌──> Fila SQS "estoque"     -> serviço de estoque
Pedido criado -> SNS
                 └──> Fila SQS "faturamento" -> serviço de faturamento
```

## Exemplo

O [`template.yaml`](template.yaml) cria um tópico com uma inscrição por
e-mail e outra para uma fila SQS (fan-out).

```bash
aws cloudformation deploy \
  --template-file sns/template.yaml \
  --stack-name estudo-sns \
  --parameter-overrides Email=voce@exemplo.com

# Confirme a inscrição pelo link que chega no e-mail, depois publique:
aws sns publish --topic-arn ARN_DO_TOPICO \
  --subject "Teste" --message "Olá, SNS!"
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://sns/template.yaml
aws cloudformation deploy --template-file sns/template.yaml \
  --stack-name estudo-sns \
  --parameter-overrides Email=voce@exemplo.com
```

**Validar o resultado**

```bash
TOPICO=$(aws cloudformation describe-stacks --stack-name estudo-sns --query "Stacks[0].Outputs[?OutputKey=='TopicoArn'].OutputValue" --output text)
aws sns publish --topic-arn $TOPICO --message '{"pedido":123}' --subject teste
aws sns list-subscriptions-by-topic --topic-arn $TOPICO
# Confirme a assinatura pelo e-mail recebido e veja a mensagem chegar;
# a fila SQS assinada também recebe uma cópia (fan-out)
```

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-sns
aws cloudformation wait stack-delete-complete --stack-name estudo-sns
```
