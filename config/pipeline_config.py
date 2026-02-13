import os
import boto3
import sagemaker
from sagemaker.workflow.parameters import (
    ParameterInteger,
    ParameterString,
    ParameterFloat,
)

# Set up SageMaker session
sagemaker_session = sagemaker.Session()
region = sagemaker_session.boto_region_name
default_bucket = sagemaker_session.default_bucket()

# Download abalone dataset locally
os.makedirs("data", exist_ok=True)

# Input data
local_input_path = "data/abalone-dataset.csv"
if not os.path.exists(local_input_path):
    s3 = boto3.resource("s3")
    s3.Bucket(f"sagemaker-example-files-prod-{region}").download_file(
        "datasets/tabular/uci_abalone/abalone.csv", local_input_path
    )

input_data_uri = sagemaker.s3.S3Uploader.upload(
    local_path=local_input_path,
    desired_s3_uri=f"s3://{default_bucket}/abalone",
    sagemaker_session=sagemaker_session
)

# Batch data
local_batch_path = "data/abalone-dataset-batch"
if not os.path.exists(local_batch_path):
    s3 = boto3.resource("s3")
    s3.Bucket(f"sagemaker-servicecatalog-seedcode-{region}").download_file(
        "dataset/abalone-dataset-batch", local_batch_path
    )

batch_data_uri = sagemaker.s3.S3Uploader.upload(
    local_path=local_batch_path,
    desired_s3_uri=f"s3://{default_bucket}/abalone",
    sagemaker_session=sagemaker_session
)

# Define pipeline parameters
processing_instance_count = ParameterInteger(name="ProcessingInstanceCount", default_value=1)
instance_type = ParameterString(name="TrainingInstanceType", default_value="ml.m5.xlarge")
model_approval_status = ParameterString(name="ModelApprovalStatus", default_value="PendingManualApproval")

input_data = ParameterString(name="InputData", default_value=input_data_uri)
batch_data = ParameterString(name="BatchData", default_value=batch_data_uri)
mse_threshold = ParameterFloat(name="MseThreshold", default_value=6.0)