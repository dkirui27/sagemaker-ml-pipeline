from sagemaker.model import Model
from sagemaker.workflow.model_step import ModelStep

def get_model_step(pipeline_session, role, image_uri, model_artifact_s3_uri):
    model = Model(
        image_uri=image_uri,
        model_data=model_artifact_s3_uri,
        sagemaker_session=pipeline_session,
        role=role,
    )

    step_create_model = ModelStep(
        name="AbaloneCreateModel",
        step_args=model.create(
            instance_type="ml.m5.large",
            accelerator_type="ml.eia1.medium",
        ),
    )

    return step_create_model, model