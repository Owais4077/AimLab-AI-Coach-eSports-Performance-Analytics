import cv2
import mediapipe as mp
import numpy as np

# Initialize Mediapipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False,
                    model_complexity=1,
                    smooth_landmarks=True,
                    enable_segmentation=False,
                    min_detection_confidence=0.5,
                    min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

def analyze_pose(frame):
    """
    Analyzes the pose in a single frame to extract landmarks and draw them.

    Args:
        frame: The video frame (as a NumPy array) to analyze.

    Returns:
        A tuple containing:
        - The pose landmarks result from Mediapipe.
        - The annotated frame with the pose skeleton drawn.
    """
    # Convert the BGR image to RGB
    image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Process the image and find pose
    results = pose.process(image_rgb)

    # Draw the pose annotation on the image
    annotated_frame = frame.copy()
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            annotated_frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing.DrawingSpec(color=(245, 117, 66), thickness=2, circle_radius=2),
            connection_drawing_spec=mp_drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2)
        )
    
    return results, annotated_frame

def calculate_aim_stability(landmarks_history):
    """
    Calculates a stability score based on the movement of wrist landmarks.
    A lower score means more stable aim.

    Args:
        landmarks_history: A list of pose landmarks results over several frames.

    Returns:
        A stability score (float). Returns 0 if not enough data.
    """
    if len(landmarks_history) < 2:
        return 0.0

    wrist_movements = []
    # We'll use the right wrist (landmark 16) as a proxy for aiming hand
    # In a real scenario, you might want to determine the dominant hand
    RIGHT_WRIST = mp_pose.PoseLandmark.RIGHT_WRIST

    for i in range(1, len(landmarks_history)):
        prev_landmarks = landmarks_history[i-1].pose_landmarks
        curr_landmarks = landmarks_history[i].pose_landmarks

        if prev_landmarks and curr_landmarks:
            prev_wrist = prev_landmarks.landmark[RIGHT_WRIST]
            curr_wrist = curr_landmarks.landmark[RIGHT_WRIST]
            
            # Calculate Euclidean distance in 2D (x, y)
            distance = np.sqrt((curr_wrist.x - prev_wrist.x)**2 + (curr_wrist.y - prev_wrist.y)**2)
            wrist_movements.append(distance)

    if not wrist_movements:
        return 0.0

    # Return the average movement distance (multiplied for a more readable score)
    stability_score = np.mean(wrist_movements) * 1000
    return stability_score

if __name__ == '__main__':
    # Example usage with a dummy video
    import os
    
    dummy_video_path = 'data/sample_gameplay.mp4'
    if not os.path.exists(dummy_video_path):
        print(f"Dummy video not found at {dummy_video_path}. Please run yolo_detection.py first to create it.")
    else:
        cap = cv2.VideoCapture(dummy_video_path)
        if not cap.isOpened():
            print(f"Error: Could not open video {dummy_video_path}")
        else:
            frame_count = 0
            landmarks_history = []
            
            while cap.isOpened() and frame_count < 150: # Process 5 seconds
                ret, frame = cap.read()
                if not ret:
                    break

                results, annotated_frame = analyze_pose(frame)
                
                if results.pose_landmarks:
                    landmarks_history.append(results)

                cv2.imshow('Pose Estimation', annotated_frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                
                frame_count += 1

            cap.release()
            cv2.destroyAllWindows()

            # After processing, calculate stability
            stability = calculate_aim_stability(landmarks_history)
            print(f"Calculated Aim Stability Score: {stability:.2f}")
            print("(Lower is better)")
