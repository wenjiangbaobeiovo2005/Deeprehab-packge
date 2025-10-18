#!/usr/bin/env python3
"""
Example usage of the deeprehab-pose package.
"""

import tempfile
import os
import cv2
import numpy as np
from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError


def create_sample_video():
    """Create a sample video for testing."""
    # Create a temporary mp4 file
    temp_video_path = tempfile.NamedTemporaryFile(suffix='.mp4', delete=False).name
    
    # Video dimensions and parameters
    width, height = 640, 480
    fps = 15
    duration = 2  # seconds
    total_frames = fps * duration
    
    # Create video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(temp_video_path, fourcc, fps, (width, height))
    
    # Write frames with simple moving objects
    for i in range(total_frames):
        # Create a frame with a moving circle
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        
        # Draw a moving circle
        center_x = int(width * (i + 1) / total_frames)
        center_y = height // 2
        cv2.circle(frame, (center_x, center_y), 30, (0, 255, 0), -1)
        
        out.write(frame)
    
    # Release the video writer
    out.release()
    return temp_video_path


def main():
    """Main function demonstrating usage of the deeprehab-pose package."""
    print("DeepRehab Pose Package Usage Example")
    print("=" * 40)
    
    # Create a sample video
    print("Creating a sample video...")
    video_path = create_sample_video()
    
    try:
        print(f"Processing video: {video_path}")
        
        # Extract landmarks from the video
        landmarks = extract_landmarks(video_path)
        
        print(f"✅ Successfully processed video")
        print(f"📊 Processed {len(landmarks)} frames")
        
        # Show information about the results
        if landmarks:
            print(f"📋 First frame has {len(landmarks[0])} landmarks")
            if landmarks[0]:  # If there are landmarks in the first frame
                lm = landmarks[0][0]  # First landmark of first frame
                print(f"📍 First landmark coordinates: x={lm.x:.3f}, y={lm.y:.3f}, z={lm.z:.3f}, visibility={lm.visibility:.3f}")
        
        # Demonstrate error handling
        print("\nTesting error handling...")
        try:
            extract_landmarks("non_existent_video.mp4")
        except InvalidVideoError as e:
            print(f"✅ Correctly caught InvalidVideoError: {e}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        # Clean up temporary file
        if os.path.exists(video_path):
            os.unlink(video_path)
            print("✅ Temporary file cleaned up")
    
    print("\n🎉 Example completed successfully!")


if __name__ == "__main__":
    main()