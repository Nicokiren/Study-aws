-- Tabela com chaves de distribuição e ordenação
CREATE TABLE vendas (
  id      INT,
  produto VARCHAR(100),
  valor   DECIMAL(10,2),
  data    DATE
)
DISTKEY(produto)   -- linhas do mesmo produto ficam no mesmo nó (joins mais rápidos)
SORTKEY(data);     -- filtros por data leem menos blocos

-- Carga em massa do S3 usando uma role IAM associada ao cluster
COPY vendas
FROM 's3://SEU-BUCKET/vendas/'
IAM_ROLE 'arn:aws:iam::123456789012:role/RedshiftLeituraS3'
FORMAT AS CSV IGNOREHEADER 1;

-- Consulta analítica
SELECT date_trunc('month', data) AS mes, SUM(valor) AS total
FROM vendas
GROUP BY 1
ORDER BY 1;
