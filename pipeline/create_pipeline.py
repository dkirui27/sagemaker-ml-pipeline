from sagemaker.workflow.pipeline import Pipeline
from sagemaker.workflow.pipeline_context import PipelineSession
from config import pipeline_config as config
import sagemaker

from utils.sagemaker_helpers import get_execution_role, get_pipeline_session

from pipeline.processing_step import get_processing_step
from pipeline.training_step import get_training_step
from pipeline.evaluation_step import get_evaluation_step
from pipeline.model_step import get_model_step
from pipeline.transform_step import get_transform_step
from pipeline.register_step import get_register_step
from pipeline.condition_step import get_condition_step


def create_pipeline():
    sagemaker_session = sagemaker.session.Session()
    pipeline_session = PipelineSession()
    region = sagemaker_session.boto_region_name
    role = sagemaker.get_execution_role()
    default_bucket = sagemaker_session.default_bucket()
    model_package_group_name = "AbaloneModelPackageGroupName"

    # Step 1: Preprocessing
    step_process = get_processing_step(
        pipeline_session,
        role,
        framework_version="1.2-1",
        instance_type=config.instance_type,
        input_data_uri=config.input_data,
    )

    # Step 2: Training
    step_train, image_uri = get_training_step(
        pipeline_session,
        role,
        region,
        default_bucket,
        step_process,
        config.instance_type,
    )

    # Step 3: Evaluation
    step_eval, evaluation_report = get_evaluation_step(
        pipeline_session,
        role,
        image_uri,
        step_train,
        step_process,
    )

    # Step 4: Model creation
    step_create_model, model = get_model_step(
        pipeline_session,
        role,
        image_uri,
        step_train.properties.ModelArtifacts.S3ModelArtifacts,
    )

    # Step 5: Transform
    step_transform = get_transform_step(
        step_create_model.properties.ModelName,
        default_bucket,
        config.batch_data,
    )

    # Step 6: Register
    step_register = get_register_step(
        model,
        model_package_group_name,
        config.model_approval_status,
        step_eval,
        evaluation_report,
    )

    # Step 7: Condition
    step_cond = get_condition_step(
        step_eval,
        evaluation_report,
        config.mse_threshold,
        step_register,
        step_create_model,
        step_transform,
    )

    pipeline = Pipeline(
        name="AbalonePipeline",
        parameters=[
            config.processing_instance_count,
            config.instance_type,
            config.model_approval_status,
            config.input_data,
            config.batch_data,
            config.mse_threshold,
        ],
        steps=[step_process, step_train, step_eval, step_cond],
        sagemaker_session=pipeline_session,
    )

    return pipeline