"""Treina e publica um modelo XGBoost (use no SageMaker Studio ou numa conta configurada)."""
import sagemaker
from sagemaker.inputs import TrainingInput

sessao = sagemaker.Session()
role = sagemaker.get_execution_role()  # role IAM do Studio/notebook
bucket = sessao.default_bucket()

# Imagem oficial do algoritmo XGBoost gerenciado pela AWS
imagem = sagemaker.image_uris.retrieve("xgboost", sessao.boto_region_name, version="1.7-1")

estimador = sagemaker.estimator.Estimator(
    imagem, role, instance_count=1, instance_type="ml.m5.large",
    output_path=f"s3://{bucket}/modelos/",
    hyperparameters={"objective": "binary:logistic", "num_round": 50},
)

# CSV sem cabeçalho: primeira coluna é o rótulo
estimador.fit({"train": TrainingInput(f"s3://{bucket}/dados/treino.csv", content_type="text/csv")})

# Cria o endpoint (cobra por hora enquanto existir!)
preditor = estimador.deploy(initial_instance_count=1, instance_type="ml.t2.medium")
# ... usar o endpoint ...
preditor.delete_endpoint()
