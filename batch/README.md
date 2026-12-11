# Batch – Processamento em lote

O AWS Batch executa **jobs de computação em lote** (milhares de tarefas) provisionando automaticamente
EC2 ou Fargate, inclusive **Spot** (até 90% mais barato).

## Conceitos

- **Job definition**: imagem do container, vCPU, memória, comando e variáveis.
- **Job**: uma execução da definição. **Array job**: centenas de cópias com um índice diferente (`AWS_BATCH_JOB_ARRAY_INDEX`).
- **Job queue**: fila com prioridade onde os jobs esperam.
- **Compute environment**: a capacidade (EC2, Spot ou Fargate) que escala de 0 até o limite configurado.
- **Dependências** entre jobs e *retry* automático.

## Batch x Lambda

Lambda: tarefas curtas (até 15 min) e orientadas a eventos. Batch: execuções longas, muita CPU/memória,
GPU, imagens próprias, renderização, simulações e processamento de dados.

## Exemplo

[`exemplo.py`](exemplo.py) envia um array job com 10 tarefas, supondo fila e definição já criadas.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e boto3 (`pip install boto3`)
- Fila e definição de job já criadas (console: *Batch > Wizard*, com Fargate)
- Ajuste os nomes da fila/definição e do bucket dentro de `exemplo.py`

**Rodar**

```bash
python batch/exemplo.py
```

**Validar o resultado**

```bash
aws batch list-jobs --job-queue NOME_DA_FILA --job-status RUNNING
aws batch describe-jobs --jobs JOB_ID --query 'jobs[].status'
aws logs tail /aws/batch/job --follow
```

**Limpar os recursos**

```bash
aws batch update-job-queue --job-queue NOME_DA_FILA --state DISABLED
aws batch delete-job-queue --job-queue NOME_DA_FILA
```
