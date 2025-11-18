import cv2
from ultralytics import YOLO
import os

# Global variable to hold the model (lazy-loaded)
model = None

def _load_model():
    """Lazy-load the YOLO model on first use."""
    global model
    if model is None:
        # Load the YOLOv8 model
        # Note: The model will be downloaded automatically on the first run.
        # Using 'yolov8n.pt' for a good balance of speed and accuracy.
        model = YOLO('yolov8n.pt')
    return model

def detect_objects(frame):
    """
    Runs YOLOv8 object detection on a single frame.

    Args:
        frame: The video frame (as a NumPy array) to analyze.

    Returns:
        A tuple containing:
        - A list of detections (bounding boxes, classes, confidence).
        - The annotated frame with bounding boxes drawn.
    """
    # Perform inference
    model = _load_model()
    results = model(frame)

    # Get annotated frame
    annotated_frame = results[0].plot()

    # Extract detection data
    # Detections are in the format: [x1, y1, x2, y2, confidence, class_id]
    detections = results[0].boxes.data.cpu().numpy()

    return detections, annotated_frame

def process_video_for_detections(video_path, output_path):
    """
    Processes a whole video to perform object detection and saves the result.
    This is a utility function and might not be directly used by the web app
    for real-time analysis, but is useful for batch processing.

    Args:
        video_path (str): Path to the input video file.
        output_path (str): Path to save the output video with detections.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video {video_path}")
        return

    # Get video properties for writer
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    
    # Define the codec and create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Get detections and the annotated frame
        _, annotated_frame = detect_objects(frame)

        # Write the frame to the output video
        out.write(annotated_frame)

    # Release everything
    cap.release()
    out.release()
    cv2.destroyAllWindows()
    print(f"Finished processing. Output video saved to {output_path}")

if __name__ == '__main__':
    # Example usage:
    # Create dummy folders if they don't exist
    if not os.path.exists('data'):
        os.makedirs('data')
    if not os.path.exists('outputs/detections'):
        os.makedirs('outputs/detections')

    # Create a dummy video file for testing if it doesn't exist
    dummy_video_path = 'data/sample_gameplay.mp4'
    if not os.path.exists(dummy_video_path):
        # Create a black screen video for demonstration
        width, height, duration, fps = 640, 480, 5, 30
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video = cv2.VideoWriter(dummy_video_path, fourcc, fps, (width, height))
        for _ in range(duration * fps):
            video.write(cv2.UMat(height, width, cv2.CV_8UC3).get())
        video.release()
        print(f"Created a dummy video at {dummy_video_path}")

    output_video_path = 'outputs/detections/detection_output.mp4'
    process_video_for_detections(dummy_video_path, output_video_path)
