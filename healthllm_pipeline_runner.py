import subprocess

services = [
    ["python", "initialize_healthllm_tables.py"],
    ["uvicorn", "healthllm_api:app", "--host", "0.0.0.0", "--port", "8060"]
]

for service in services:
    subprocess.Popen(service)

input()
