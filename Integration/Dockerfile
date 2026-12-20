FROM public.ecr.aws/lambda/python:3.12

# Install only the dependencies needed on AWS Lambda
COPY requirements-lambda.txt .
RUN pip install --no-cache-dir -r requirements-lambda.txt

# Copy application code and trained ML models
COPY api.py run_predictions.py ./
COPY simulatorfldr/ml/inference.py ./simulatorfldr/ml/inference.py
COPY simulatorfldr/ml/models/ ./simulatorfldr/ml/models/

# Ensure simulatorfldr is importable as a namespace/package
CMD ["api.handler"]
