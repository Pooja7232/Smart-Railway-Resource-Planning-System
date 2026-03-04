def recommend_resources(predicted_passengers, current_coaches):
    
    capacity_per_coach = 72
    total_capacity = current_coaches * capacity_per_coach
    
    if predicted_passengers > total_capacity:
        extra_coaches = (predicted_passengers - total_capacity) // capacity_per_coach + 1
        return f"Add {extra_coaches} extra coaches"
    
    elif predicted_passengers < total_capacity * 0.5:
        return "Consider reducing coaches"
    
    else:
        return "Current allocation is optimal"