"""CDK em Python: bucket S3 + Lambda com permissão de leitura."""
import aws_cdk as cdk
from aws_cdk import aws_lambda as _lambda
from aws_cdk import aws_s3 as s3
from constructs import Construct


class EstudoStack(cdk.Stack):
    def __init__(self, scope: Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)

        bucket = s3.Bucket(
            self, "Bucket",
            versioned=True,
            removal_policy=cdk.RemovalPolicy.DESTROY,  # remove junto com a stack (só para estudo)
            auto_delete_objects=True,
        )

        funcao = _lambda.Function(
            self, "Funcao",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="index.handler",
            code=_lambda.Code.from_inline("def handler(e, c): return 'ok'"),
            environment={"BUCKET": bucket.bucket_name},
        )

        # Uma linha cria a política IAM com o mínimo de permissões
        bucket.grant_read(funcao)


app = cdk.App()
EstudoStack(app, "EstudoCdk")
app.synth()
