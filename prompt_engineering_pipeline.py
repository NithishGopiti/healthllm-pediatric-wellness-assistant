def build_prompt(patient_age, topic, user_query):

    return f'''
You are a pediatric wellness AI assistant.

Patient Age:
{patient_age}

Health Topic:
{topic}

User Question:
{user_query}

Provide safe, age-aware wellness guidance.
'''
