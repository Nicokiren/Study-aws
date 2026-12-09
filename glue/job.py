"""Job Glue (PySpark): converte CSV em Parquet particionado."""
import sys

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext

args = getResolvedOptions(sys.argv, ["JOB_NAME", "ORIGEM", "DESTINO"])
glue = GlueContext(SparkContext.getOrCreate())
job = Job(glue)
job.init(args["JOB_NAME"], args)

# Lê o CSV (com cabeçalho) do S3
df = glue.spark_session.read.option("header", "true").csv(args["ORIGEM"])

# Parquet é colunar e comprimido: consultas ficam mais rápidas e baratas
df.write.mode("overwrite").partitionBy("ano").parquet(args["DESTINO"])

job.commit()
