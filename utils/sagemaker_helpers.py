import sagemaker
from sagemaker.workflow.pipeline_context import PipelineSession

def get_pipeline_session():
    return PipelineSession()

def get_execution_role():
    return sagemaker.get_execution_role()


