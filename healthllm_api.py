from fastapi import FastAPI

from prompt_engineering_pipeline import build_prompt
from transformer_inference_engine import generate_response
from personalization_engine import personalize_response

app = FastAPI()

@app.get("/health")
def health():
    return {
        "status": "healthllm_platform_running"
    }

@app.post("/generate-guidance")
def generate(payload: dict):

    prompt = build_prompt(
        payload["patient_age"],
        payload["topic"],
        payload["question"]
    )

    response = generate_response(prompt)

    profile = personalize_response(
        payload["patient_age"]
    )

    return {
        "profile": profile,
        "response": response
    }
