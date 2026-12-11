# DynamoDB

O DynamoDB é um banco de dados **NoSQL chave-valor** totalmente gerenciado.
Não há servidor para cuidar, escala automaticamente e responde em milissegundos.

## Conceitos principais

- **Tabela**: coleção de itens. Não tem schema fixo além da chave.
- **Item**: um registro (como uma linha), com até 400 KB.
- **Atributo**: um campo do item (string, número, lista, mapa...).
- **Chave primária**, que pode ser:
  - **Partition key (PK)** sozinha: ex.: `usuarioId`.
  - **Partition key + Sort key (SK)**: ex.: `usuarioId` + `dataPedido`.
    Permite buscar vários itens da mesma PK ordenados pela SK.
- **Índices secundários (GSI/LSI)**: permitem consultar por outros atributos.

## Query x Scan

- **Query**: busca pela partition key. Rápida e barata. **Prefira sempre.**
- **Scan**: lê a tabela inteira. Lenta e cara em tabelas grandes.

Por isso, no DynamoDB você **modela a tabela pensando nas consultas** que vai fazer,
ao contrário de bancos relacionais.

## Modos de capacidade

| Modo | Como cobra | Quando usar |
|------|------------|-------------|
| **On-demand** | Por requisição | Tráfego imprevisível, estudos |
| **Provisionado** | Por capacidade reservada (RCU/WCU) | Tráfego estável e previsível |

## Outros recursos

- **TTL**: apaga itens automaticamente após uma data.
- **Streams**: emite eventos a cada alteração (ótimo para disparar Lambdas).
- **Point-in-time recovery**: backup contínuo para restaurar a tabela.

## Exemplo

- [`template.yaml`](template.yaml): tabela `estudo-pedidos` com PK + SK, on-demand e TTL.
- [`exemplo.py`](exemplo.py): inserir, buscar e consultar itens com boto3.

```bash
aws cloudformation deploy --template-file dynamodb/template.yaml --stack-name estudo-dynamodb
python dynamodb/exemplo.py
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e boto3 (`pip install boto3`)

**Rodar**

```bash
aws cloudformation deploy --template-file dynamodb/template.yaml --stack-name estudo-dynamodb
python dynamodb/exemplo.py
```

**Validar o resultado**

```bash
aws dynamodb describe-table --table-name estudo-pedidos --query Table.TableStatus
aws dynamodb scan --table-name estudo-pedidos --max-items 5
```

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-dynamodb
```
