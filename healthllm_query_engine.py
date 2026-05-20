TOP_TOPIC_QUERY = '''
SELECT
    recommendation_type,
    COUNT(*) AS total_requests
FROM conversation_history
GROUP BY recommendation_type
'''
