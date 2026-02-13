import sys
import os

# Add the parent directory to the path so relative imports work
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from pipeline.create_pipeline import create_pipeline
from utils.sagemaker_helpers import get_execution_role

if __name__ == "__main__":
    # Instantiate the pipeline
    pipeline = create_pipeline()
    
    # Get the IAM role for execution
    role = get_execution_role()
    
    # Register or update the pipeline
    pipeline.upsert(role_arn=role)
    
    # Start the pipeline execution
    execution = pipeline.start()
    print(f"Pipeline started. Execution ARN: {execution.arn}")