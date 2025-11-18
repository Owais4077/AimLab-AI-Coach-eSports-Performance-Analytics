import os
from flask import Flask, request, redirect, url_for, render_template, send_from_directory
from werkzeug.utils import secure_filename
import sys

# Add the project root to the Python path
# This is necessary to import from the 'src' directory
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.video_processor import process_video

# --- Flask App Configuration ---
UPLOAD_FOLDER = 'data/uploads'
STATIC_FOLDER = 'app/static' # To serve generated heatmaps
ALLOWED_EXTENSIONS = {'mp4', 'mov', 'avi'}

app = Flask(__name__, static_folder=STATIC_FOLDER, template_folder='templates')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['STATIC_FOLDER'] = STATIC_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100 MB max upload size

# Ensure the upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# Ensure a folder for analytics output exists
os.makedirs(os.path.join(app.config['STATIC_FOLDER'], 'analytics'), exist_ok=True)


def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            video_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(video_path)

            # --- Start Analysis ---
            # The directory where heatmaps and other static results will be saved
            output_analytics_dir = os.path.join(app.config['STATIC_FOLDER'], 'analytics')
            
            # This is the core processing step
            results = process_video(video_path, output_analytics_dir)
            
            if "error" in results:
                # Handle potential errors during processing
                return render_template('error.html', error_message=results["error"])

            # Render the results page with the analysis data
            return render_template('results.html', results=results)

    return render_template('index.html')

@app.route('/static/analytics/<filename>')
def uploaded_file(filename):
    """Serves the generated heatmap images."""
    return send_from_directory(os.path.join(app.config['STATIC_FOLDER'], 'analytics'), filename)


if __name__ == '__main__':
    app.run(debug=True)
