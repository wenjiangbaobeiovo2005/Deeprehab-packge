#!/usr/bin/env python3
"""
Example of integrating deeprehab_pose package into a web application using FastAPI.
This shows a more modern approach to building web APIs.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
import os
import tempfile
from deeprehab_pose import extract_landmarks, InvalidVideoError
from typing import Dict, Any


def create_app():
    """Create a FastAPI web application that uses deeprehab_pose."""
    app = FastAPI(
        title="DeepRehab Pose Analysis API",
        description="API for analyzing human pose in videos for rehabilitation purposes",
        version="0.1.0"
    )
    
    @app.get("/", response_class=HTMLResponse)
    async def root():
        """Serve the main page with upload form."""
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>DeepRehab Pose Analysis</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; background: #f0f2f5; }
                .container { max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
                h1 { color: #2c3e50; text-align: center; }
                .upload-form { border: 2px dashed #3498db; padding: 30px; text-align: center; border-radius: 5px; }
                input[type="file"] { margin: 20px 0; padding: 10px; }
                input[type="submit"] { background: #3498db; color: white; border: none; padding: 12px 24px; border-radius: 5px; cursor: pointer; font-size: 16px; }
                input[type="submit"]:hover { background: #2980b9; }
                .result { margin-top: 20px; padding: 15px; border-radius: 5px; }
                .success { background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
                .error { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>DeepRehab Pose Analysis</h1>
                <div class="upload-form">
                    <h2>Upload Video for Pose Analysis</h2>
                    <form action="/upload" method="post" enctype="multipart/form-data">
                        <input type="file" name="video" accept=".mp4,.avi" required>
                        <br>
                        <input type="submit" value="Analyze Pose">
                    </form>
                </div>
            </div>
        </body>
        </html>
        """
    
    @app.post("/upload")
    async def upload_video(video: UploadFile = File(...)):
        """Handle video upload and pose analysis via form."""
        try:
            # Save uploaded file to a temporary location
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
            content = await video.read()
            temp_file.write(content)
            temp_file.close()
            
            # Process the video with deeprehab_pose
            landmarks = extract_landmarks(temp_file.name)
            
            # Prepare result data
            frame_count = len(landmarks)
            total_landmarks = sum(len(frame) for frame in landmarks)
            avg_landmarks = total_landmarks / frame_count if frame_count > 0 else 0
            
            # Clean up temporary file
            os.unlink(temp_file.name)
            
            # Return result page
            return HTMLResponse(f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Analysis Result</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 40px; background: #f0f2f5; }}
                    .container {{ max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }}
                    h1 {{ color: #2c3e50; text-align: center; }}
                    .result {{ padding: 20px; border-radius: 5px; text-align: center; }}
                    .success {{ background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>Analysis Result</h1>
                    <div class="result success">
                        <h2>Successfully processed video!</h2>
                        <p>Frames processed: {frame_count}</p>
                        <p>Total landmarks detected: {total_landmarks}</p>
                        <p>Average landmarks per frame: {avg_landmarks:.1f}</p>
                        <a href="/">Upload another video</a>
                    </div>
                </div>
            </body>
            </html>
            """)
            
        except InvalidVideoError as e:
            raise HTTPException(status_code=400, detail=f"Invalid video file: {str(e)}")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error processing video: {str(e)}")
        finally:
            # Clean up temporary file
            if 'temp_file' in locals():
                os.unlink(temp_file.name)
    
    @app.post("/api/analyze", response_model=Dict[str, Any])
    async def api_analyze(video: UploadFile = File(...)):
        """API endpoint for pose analysis."""
        try:
            # Save uploaded file to a temporary location
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
            content = await video.read()
            temp_file.write(content)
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
            return {
                "success": True,
                "frame_count": frame_count,
                "total_landmarks": total_landmarks,
                "avg_landmarks_per_frame": avg_landmarks,
                "message": f"Successfully processed {frame_count} frames"
            }
            
        except InvalidVideoError as e:
            raise HTTPException(status_code=400, detail=f"Invalid video file: {str(e)}")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error processing video: {str(e)}")
        finally:
            # Clean up temporary file
            if 'temp_file' in locals():
                os.unlink(temp_file.name)
    
    @app.get("/health")
    async def health_check():
        """Health check endpoint."""
        return {"status": "healthy", "service": "DeepRehab Pose Analysis"}
    
    return app


def main():
    """Instructions for running the web application."""
    print("🚀 DeepRehab Pose Analysis Web API")
    print("=" * 40)
    print("To run this application:")
    print("1. Install required packages:")
    print("   pip install fastapi uvicorn python-multipart")
    print()
    print("2. Run the application:")
    print("   uvicorn fastapi_integration:create_app --host 0.0.0.0 --port 8000 --reload")
    print()
    print("3. Access the application:")
    print("   Web UI: http://localhost:8000")
    print("   API docs: http://localhost:8000/docs")
    print("   Health check: http://localhost:8000/health")


if __name__ == "__main__":
    main()