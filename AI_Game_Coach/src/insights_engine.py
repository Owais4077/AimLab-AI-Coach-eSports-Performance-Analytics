import numpy as np

def calculate_accuracy(total_shots, hit_shots):
    """
    Calculates the player's accuracy.

    Args:
        total_shots (int): Total number of shots fired.
        hit_shots (int): Number of shots that hit an enemy.

    Returns:
        float: Accuracy percentage. Returns 0.0 if no shots were fired.
    """
    if total_shots == 0:
        return 0.0
    return (hit_shots / total_shots) * 100

def calculate_movement_efficiency(player_positions, total_time_seconds):
    """
    Calculates a movement efficiency score. A simple version could be the
    total distance traveled over time. A more advanced version could penalize
    standing still for too long or moving too predictably.

    Args:
        player_positions (list of tuples): A list of (x, y) coordinates of the player.
        total_time_seconds (float): The total duration of the gameplay segment in seconds.

    Returns:
        float: A movement efficiency score.
    """
    if not player_positions or total_time_seconds == 0:
        return 0.0

    total_distance = 0
    for i in range(1, len(player_positions)):
        p1 = player_positions[i-1]
        p2 = player_positions[i]
        total_distance += np.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

    # Normalize by time to get distance per second
    # The "score" can be this value, perhaps scaled.
    # A higher value means the player covered more ground.
    # This is a very basic metric and would need context to be useful.
    movement_score = total_distance / total_time_seconds
    return movement_score

def rate_weapon_handling(aim_stability_score, recoil_control_metric):
    """
    Provides a qualitative rating for weapon handling based on numerical scores.

    Args:
        aim_stability_score (float): A score representing aim stability (lower is better).
        recoil_control_metric (float): A score for recoil control (e.g., vertical mouse movement
                                       during firing).

    Returns:
        str: A rating like 'Excellent', 'Good', 'Average', 'Needs Improvement'.
    """
    # This is a heuristic-based rating.
    # The thresholds would need to be tuned based on real data.
    combined_score = aim_stability_score + recoil_control_metric

    if combined_score < 50:
        return "Excellent"
    elif combined_score < 100:
        return "Good"
    elif combined_score < 150:
        return "Average"
    else:
        return "Needs Improvement"

def analyze_engagements(detection_data):
    """
    Analyzes enemy engagements from detection data.

    Args:
        detection_data (list): A list of detection results from YOLO, where each
                               result contains info about detected objects (enemies).

    Returns:
        dict: A summary of engagements, e.g., number of enemies detected,
              average engagement distance, etc.
    """
    num_enemies_detected = 0
    # In a real implementation, you would track individual enemies across frames
    # to count unique engagements. For this example, we'll keep it simple.
    
    for frame_detections in detection_data:
        # Assuming '0' is the class ID for 'person' or 'enemy'
        enemy_class_id = 0 
        for detection in frame_detections:
            # detection format: [x1, y1, x2, y2, conf, class_id]
            if int(detection[5]) == enemy_class_id:
                num_enemies_detected += 1
    
    # This is a very rough count. A real system needs tracking.
    engagement_summary = {
        "total_enemy_appearances": num_enemies_detected,
        "primary_engagement_type": "Mid-range" # Placeholder
    }
    return engagement_summary


if __name__ == '__main__':
    # Example Usage
    
    # 1. Accuracy
    accuracy = calculate_accuracy(total_shots=100, hit_shots=25)
    print(f"Player Accuracy: {accuracy:.2f}%")

    # 2. Movement Efficiency
    # Simulate player positions over 60 seconds
    positions = [(100 + i, 200) for i in range(50)] # Moving in a straight line
    efficiency = calculate_movement_efficiency(positions, total_time_seconds=60)
    print(f"Movement Score (distance/sec): {efficiency:.2f}")

    # 3. Weapon Handling
    # Lower aim_stability is better. Let's assume recoil_control is similar.
    handling_rating = rate_weapon_handling(aim_stability_score=45.0, recoil_control_metric=30.0)
    print(f"Weapon Handling Rating: {handling_rating}")

    # 4. Engagements
    # Simulate detection data from 3 frames
    # [x1, y1, x2, y2, conf, class_id]
    mock_detections = [
        [[100, 100, 150, 150, 0.9, 0]], # Frame 1: 1 enemy
        [[110, 110, 160, 160, 0.88, 0]], # Frame 2: 1 enemy
        [] # Frame 3: 0 enemies
    ]
    engagement_analysis = analyze_engagements(mock_detections)
    print(f"Engagement Analysis: {engagement_analysis}")
