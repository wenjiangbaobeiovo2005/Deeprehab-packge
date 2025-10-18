#!/usr/bin/env python3
"""
Example of integrating deeprehab_pose package into a web application.
This shows how to use the package in a web context with Flask.
"""

from flask import Flask, request, jsonify, render_template_string
import os
import tempfile
from deeprehab_pose import extract_landmarks, InvalidVideoError


def create_app():
    """Create a Flask web application that uses deeprehab_pose."""
    app = Flask(__name__)
    
    # HTML template for the upload page
    HTML_TEMPLATE = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>DeepRehab Pose Analysis</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 600px; margin: 0 auto; }
            .upload-form { border: 2px dashed #ccc; padding: 20px; text-align: center; }
            input[type="file"] { margin: 10px 0; }
            .result { margin-top: 20px; padding: 15px; background: #f5f5f5; }
            .error { color: red; }
            .success { color: green; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>DeepRehab Pose Analysis</h1>
            <div class="upload-form">
                <h2>Upload Video for Pose Analysis</h2>
                <form method="POST" enctype="multipart/form-data">
                    <input type="file" name="video" accept=".mp4,.avi" required>
                    <br>
                    <input type="submit" value="Analyze Pose">
                </form>
            </div>
            {% if result %}
            <div class="result {{ 'success' if not error else 'error' }}">
                <h3>Analysis Result:</h3>
                {% if error %}
                    <p class="error">{{ error }}</p>
                {% else %}
                    <p class="success">Successfully processed video!</p>
                    <p>Frames processed: {{ result.frame_count }}</p>
                    <p>Total landmarks detected: {{ result.total_landmarks }}</p>
                    <p>Average landmarks per frame: {{ "%.1f"|format(result.avg_landmarks_per_frame) }}</p>
                {% endif %}
            </div>
            {% endif %}
        </div>
    </body>
    </html>
    """
    
    @app.route('/', methods=['GET', 'POST'])
    def index():
        """Handle video upload and pose analysis."""
        result = None
        error = None
        
        if request.method == 'POST':
            # Check if file was uploaded
            if 'video' not in request.files:
                error = "No video file provided"
            else:
                file = request.files['video']
                if file.filename == '':
                    error = "No video file selected"
                else:
                    try:
                        # Save uploaded file to a temporary location
                        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
                        file.save(temp_file.name)
                        temp_file.close()
                        
                        # Process the video with deeprehab_pose
                        landmarks = extract_landmarks(temp_file.name)
                        
                        # Prepare result data
                        frame_count = len(landmarks)
                        total_landmarks = sum(len(frame) for frame in landmarks)
                        avg_landmarks = total_landmarks / frame_count if frame_count > 0 else 0
                        
                        result = {
                            'frame_count': frame_count,
                            'total_landmarks': total_landmarks,
                            'avg_landmarks_per_frame': avg_landmarks
                        }
                        
                    except InvalidVideoError as e:
                        error = f"Invalid video file: {str(e)}"
                    except Exception as e:
                        error = f"Error processing video: {str(e)}"
                    finally:
                        # Clean up temporary file
                        if 'temp_file' in locals():
                            os.unlink(temp_file.name)
        
        # Render template with result data
        return render_template_string(HTML_TEMPLATE, result=result, error=error)
    
    @app.route('/api/analyze', methods=['POST'])
    def api_analyze():
        """API endpoint for pose analysis."""
        # Check if file was uploaded
        if 'video' not in request.files:
            return jsonify({'error': 'No video file provided'}), 400
        
        file = request.files['video']
        if file.filename == '':
            return jsonify({'error': 'No video file selected'}), 400
        
        try:
            # Save uploaded file to a temporary location
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
            file.save(temp_file.name)
            temp_file.close()
            
            # Process the video with deeprehab_pose
            landmarks = extract_landmarks(temp_file.name)
            
            # Prepare result data
            frame_count = len(landmarks)
            total_landmarks = sum(len(frame) for frame in landmarks)
            avg_landmarks = total_landmarks / frame_count if frame_count > 0 else 0
            
            # Clean up temporary file
            os.unlink(temp_file.name)
            
            # Return JSON response
            return jsonify({
                'success': True,
                'frame_count': frame_count,
                'total_landmarks': total_landmarks,
                'avg_landmarks_per_frame': avg_landmarks,
                'message': f'Successfully processed {frame_count} frames'
            })
            
        except InvalidVideoError as e:
            return jsonify({'error': f'Invalid video file: {str(e)}'}), 400
        except Exception as e:
            return jsonify({'error': f'Error processing video: {str(e)}'}), 500
    
    return app


def main():
    """Run the web application."""
    print("🚀 Starting DeepRehab Pose Analysis Web App...")
    print("📂 Make sure you have Flask installed: pip install flask")
    print("🌐 Visit http://localhost:5000 to use the application")
    
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)


if __name__ == "__main__":
    main()