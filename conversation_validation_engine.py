def validate_conversation(payload):

    required_fields = [
        "patient_age",
        "topic",
        "question"
    ]

    for field in required_fields:

        if field not in payload:
            return False

    return True
