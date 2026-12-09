-- Banco e tabela externa sobre arquivos CSV no S3 (os dados não são copiados)
CREATE DATABASE IF NOT EXISTS estudo;

CREATE EXTERNAL TABLE IF NOT EXISTS estudo.vendas (
  id      int,
  produto string,
  valor   double,
  ano     int
)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
LOCATION 's3://SEU-BUCKET/vendas/'
TBLPROPERTIES ('skip.header.line.count' = '1');

-- Total vendido por produto em 2025
SELECT produto, SUM(valor) AS total
FROM estudo.vendas
WHERE ano = 2025
GROUP BY produto
ORDER BY total DESC;
