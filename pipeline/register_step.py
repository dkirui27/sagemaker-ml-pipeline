from sagemaker.model_metrics import MetricsSource, ModelMetrics
from sagemaker.workflow.model_step import ModelStep

def get_register_step(model, model_package_group_name, approval_status, step_eval, evaluation_report):
    # Grab the S3 URI for the evaluation output
    evaluation_s3_uri = step_eval.arguments["ProcessingOutputConfig"]["Outputs"][0]["S3Output"]["S3Uri"]

    model_metrics = ModelMetrics(
        model_statistics=MetricsSource(
            s3_uri=f"{evaluation_s3_uri}/evaluation.json",
            content_type="application/json",
        )
    )

    register_args = model.register(
        content_types=["text/csv"],
        response_types=["text/csv"],
        inference_instances=["ml.t2.medium", "ml.m5.xlarge"],
        transform_instances=["ml.m5.xlarge"],
        model_package_group_name=model_package_group_name,
        approval_status=approval_status,
        model_metrics=model_metrics,
    )

    return ModelStep(name="AbaloneRegisterModel", step_args=register_args)