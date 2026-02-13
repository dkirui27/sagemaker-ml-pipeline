# Abalone SageMaker Pipeline (Standalone Version)

This project is a refactored version of a SageMaker pipeline originally written in a Jupyter notebook (abalone-pipeline.ipynb). It has been modularized into standalone Python scripts suitable for running via the terminal or integrating into CI/CD systems.

---

## 📁 Project Structure

```
abalone_pipeline/
├── config/
│   └── pipeline_config.py         # Defines pipeline parameters
├── evaluation/
│   └── evaluate.py                # Evaluation logic for model performance
├── preprocessing/
│   └── preprocess.py              # Script for data preprocessing
├── pipeline/
│   ├── processing_step.py         # Script that defines the processing step in the pipeline
│   ├── training_step.py           # Script that defines the training step in the pipeline
│   ├── evaluation_step.py         # Script that defines the evaluation step in the pipeline
│   ├── model_step.py              # Script that defines the step that creates the model in the pipeline
│   ├── transform_step.py          # Script that defines the batch transform step in the pipline
│   ├── register_step.py           # Script that defines the model registration step in the pipeline
│   ├── condition_step.py          # Script that defines the conditional logic in the pipeline
│   └── create_pipeline.py         # Pipeline definition and step linking
├── run/
│   └── run_pipeline.py            # Script to trigger pipeline execution
├── utils/
│   └── sagemaker_helpers.py       # Session and role utilities
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

---

## ▶️ Quick Start

1. **Install requirements and dependencies**

Note: This Quickstart guide assumes that the pipeline is being run in the SageMaker Terminal via JupyterLab
```bash
cd pantheon-MLPlatform/projects/sagemaker_projects/abalone/abalone_pipeline
python3 -m venv venv 
source venv/bin/activate 
pip install -r requirements.txt
```

2. **Set AWS Credentials**

Make sure your terminal session has access to appropriate AWS credentials (via `~/.aws/credentials`, environment variables, or an IAM role in a SageMaker notebook).

3. **Run the Pipeline**

```bash
python3 run/run_pipeline.py
```

This script will create or update the pipeline and start execution.

---

## 🧩 Notes

- The pipeline includes:
  - Preprocessing using `SKLearnProcessor`
  - Training using `XGBoost`
  - Model evaluation
  - Conditional logic based on MSE threshold (if applicable)

- The original data is expected in S3. If you modify the dataset or bucket, update `pipeline_config.py`.

---
