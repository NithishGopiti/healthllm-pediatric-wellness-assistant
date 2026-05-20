import pandas as pd

def generate_analytics(records):

    dataframe = pd.DataFrame(records)

    analytics = dataframe.groupby(
        "topic"
    ).size().reset_index(name="total_queries")

    analytics.to_csv(
        "healthllm_analytics.csv",
        index=False
    )

    return analytics
