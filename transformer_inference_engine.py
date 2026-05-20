from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="distilgpt2"
)

def generate_response(prompt):

    response = generator(
        prompt,
        max_length=120,
        num_return_sequences=1
    )

    return response[0]["generated_text"]
