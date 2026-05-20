FROM python:3.11

WORKDIR /healthllm_platform

COPY . .

RUN pip install -r healthllm_requirements.txt

CMD ["python", "healthllm_pipeline_runner.py"]
