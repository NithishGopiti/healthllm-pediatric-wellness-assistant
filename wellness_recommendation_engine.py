recommendations = {
    "nutrition": "Encourage balanced meals with vegetables and hydration.",
    "sleep": "Maintain healthy sleep routines and reduce screen exposure.",
    "exercise": "Promote outdoor activities and regular movement."
}

def fetch_recommendation(topic):

    return recommendations.get(
        topic,
        "General wellness guidance"
    )
