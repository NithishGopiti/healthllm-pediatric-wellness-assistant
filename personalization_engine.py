def personalize_response(patient_age):

    if patient_age < 5:
        return "Toddler Wellness Guidance"

    if patient_age < 12:
        return "Child Wellness Guidance"

    return "Teen Wellness Guidance"
