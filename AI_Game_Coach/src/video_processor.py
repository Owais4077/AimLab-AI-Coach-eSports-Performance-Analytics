import cv2
import os
import numpy as np
# ML libraries are removed due to environment incompatibility.
# from AI_Game_Coach.src.yolo_detection import detect_objects
# from AI_Game_Coach.src.pose_estimation import analyze_pose, calculate_aim_stability
from AI_Game_Coach.src.heatmap_generator import HeatmapGenerator
from AI_Game_Coach.src.insights_engine import (
    calculate_accuracy,
    calculate_movement_efficiency,
    rate_weapon_handling,
    analyze_engagements
)
from AI_Game_Coach.src.coach_agent import generate_coaching_feedback

def process_video(video_path, output_dir):
    """
    Processes the gameplay video to extract analytics and generate reports.
    NOTE: This version is modified to run without ML libraries. It will generate
    mock data instead of analyzing the video content.

    Args:
        video_path (str): Path to the input video file.
        output_dir (str): Directory to save output files (heatmaps, etc.).

    Returns:
        dict: A dictionary containing all the analysis results.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return {"error": f"Could not open video {video_path}"}

    # Get video properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()

    print("--- RUNNING IN MOCK MODE ---")
    print("ML libraries are disabled. Generating sample analytics.")

    # --- Generate Mock Data and Heatmaps ---
    movement_heatmap = HeatmapGenerator(width, height)
    firing_heatmap = HeatmapGenerator(width, height)

    # Simulate player positions for heatmap
    player_positions = []
    for _ in range(150):
        x = int(np.random.normal(loc=width/2, scale=width/4))
        y = int(np.random.normal(loc=height/2, scale=height/4))
        player_positions.append((x,y))
        movement_heatmap.add_point(x, y, weight=2)

    # Simulate firing positions
    for _ in range(20):
        idx = np.random.randint(0, len(player_positions))
        x, y = player_positions[idx]
        firing_heatmap.add_point(x, y, weight=10)

    # --- Consolidate and Calculate Final Metrics (from Mock Data) ---

    # 1. Generate and save heatmaps
    movement_map_path = os.path.join(output_dir, 'movement_heatmap.png')
    firing_map_path = os.path.join(output_dir, 'firing_heatmap.png')
    
    base_img = np.zeros((height, width, 3), dtype=np.uint8) # Black background
    movement_img = movement_heatmap.generate_heatmap_image(base_image=base_img)
    firing_img = firing_heatmap.generate_heatmap_image(base_image=base_img, colormap=cv2.COLORMAP_HOT)
    
    cv2.imwrite(movement_map_path, movement_img)
    cv2.imwrite(firing_map_path, firing_img)

    # 2. Calculate Insights from Mock Data
    accuracy = calculate_accuracy(total_shots=100, hit_shots=22)
    movement_score = calculate_movement_efficiency(player_positions, total_time_seconds=60)
    # Mock scores for weapon handling
    weapon_handling = rate_weapon_handling(aim_stability_score=80.0, recoil_control_metric=60.0)
    engagement_summary = analyze_engagements([]) # Pass empty data

    # 3. Compile metrics for the coach
    final_metrics = {
        'accuracy': accuracy,
        'movement_score': movement_score,
        'weapon_handling': weapon_handling,
        'tactical_suggestion': 'Review positioning after engaging an enemy. (Sample Data)',
        'engagement_summary': {"total_enemy_appearances": 15, "primary_engagement_type": "Mid-range (Sample)"}
    }

    # 4. Get AI Coach Feedback
    coaching_feedback = generate_coaching_feedback(final_metrics)

    # --- Prepare Final Output ---
    analysis_results = {
        "player_accuracy_percent": f"{accuracy:.2f}",
        "movement_score": f"{movement_score:.2f}",
        "weapon_handling_rating": weapon_handling,
        "tactical_suggestion": final_metrics['tactical_suggestion'],
        "engagement_analysis": final_metrics['engagement_summary'],
        "ai_coach_feedback": coaching_feedback,
        "movement_heatmap_path": 'movement_heatmap.png', # Relative path for web app
        "firing_heatmap_path": 'firing_heatmap.png' # Relative path for web app
    }

    return analysis_results

if __name__ == '__main__':
    # Example usage:
    output_folder = 'outputs/analytics'
    
    # Create a dummy video file for testing if it doesn't exist
    dummy_video_path = 'data/sample_gameplay.mp4'
    if not os.path.exists(dummy_video_path):
        if not os.path.exists('data'):
            os.makedirs('data')
        width, height, duration, fps = 640, 480, 5, 30
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video = cv2.VideoWriter(dummy_video_path, fourcc, fps, (width, height))
        for _ in range(duration * fps):
            video.write(np.zeros((height, width, 3), dtype=np.uint8))
        video.release()
        print(f"Created a dummy video at {dummy_video_path}")

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        
    print("Starting video processing (mock mode)...")
    results = process_video(dummy_video_path, output_folder)
    print("\n--- Analysis Complete (Mock Data) ---")
    for key, value in results.items():
        if key != 'ai_coach_feedback':
            print(f"- {key}: {value}")
    
    print("\n--- AI Coach Feedback (from Mock Data) ---")
    print(results.get('ai_coach_feedback', 'N/A'))
    print("-------------------------------------------\n")
    print(f"Heatmaps saved in {output_folder}")
