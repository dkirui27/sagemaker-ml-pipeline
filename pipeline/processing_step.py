from sagemaker.workflow.steps import ProcessingStep
from sagemaker.sklearn.processing import SKLearnProcessor
from sagemaker.processing import ProcessingInput, ProcessingOutput

def get_processing_step(pipeline_session, role, framework_version, instance_type, input_data_uri):
    sklearn_processor = SKLearnProcessor(
        framework_version=framework_version,
        instance_type=instance_type,
        instance_count=1,
        base_job_name="sklearn-abalone-process",
        role=role,
        sagemaker_session=pipeline_session,
    )

    processor_args = sklearn_processor.run(
        inputs=[ProcessingInput(source=input_data_uri, destination="/opt/ml/processing/input")],
        outputs=[
            ProcessingOutput(output_name="train", source="/opt/ml/processing/train"),
            ProcessingOutput(output_name="validation", source="/opt/ml/processing/validation"),
            ProcessingOutput(output_name="test", source="/opt/ml/processing/test"),
        ],
        code="preprocessing/preprocess.py",
    )

    return ProcessingStep(name="AbaloneProcess", step_args=processor_args)