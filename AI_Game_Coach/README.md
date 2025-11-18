# AI Game Coach – eSports Analytics Assistant

This project is a web-based application that analyzes gameplay footage from FPS games like Valorant, CS2, and PUBG to provide coaching insights and performance metrics.

## Features

- **Video Upload**: Upload your gameplay footage for analysis.
- **Object Detection**: Uses YOLOv8 to detect enemies, weapons, and movement patterns.
- **Pose Estimation**: Employs Mediapipe to analyze aim stability, recoil control, and reaction time.
- **Heatmap Generation**: Visualizes player movement zones and firing hotspots.
- **AI Coaching**: An LLM-powered agent provides feedback on accuracy, movement, and tactical decisions, along with suggested improvements.
- **Web Interface**: A Flask application provides an easy-to-use interface for uploading videos and viewing results.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd AI_Game_Coach
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  **Start the Flask application:**
    ```bash
    python app/app.py
    ```

2.  **Access the web interface:**
    Open your web browser and navigate to `http://127.0.0.1:5000`.

3.  **Upload and Analyze:**
    Use the web form to upload your gameplay video. The analysis will start automatically, and the results will be displayed on a new page.
