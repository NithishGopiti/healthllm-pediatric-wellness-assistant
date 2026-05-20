from faker import Faker
import random
import json

fake = Faker()

WELLNESS_TOPICS = [
    "nutrition",
    "hydration",
    "sleep",
    "exercise",
    "mental_health"
]

def generate_profile():

    return {
        "patient_age": random.randint(2, 16),
        "topic": random.choice(WELLNESS_TOPICS),
        "question": fake.sentence(nb_words=12)
    }

if __name__ == "__main__":

    for _ in range(5):
        print(json.dumps(generate_profile()))
