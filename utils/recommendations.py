# utils/recommendations.py
def recommend_resources(predicted_passengers, current_coaches):
    # Simple logic: 1 coach per 100 passengers
    required_coaches = (predicted_passengers // 100) + 1
    additional_coaches = max(0, required_coaches - current_coaches)
    return additional_coaches