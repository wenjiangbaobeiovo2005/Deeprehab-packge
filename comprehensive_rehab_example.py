#!/usr/bin/env python3
"""
Comprehensive example showing how to use both deeprehab-pose and deeprehab-angles packages
for rehabilitation analysis.
"""

import tempfile
import os
from deeprehab_pose import extract_landmarks, InvalidVideoError, Landmark as PoseLandmark
from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark as AngleLandmark


def analyze_rehab_video(video_path):
    """
    Analyze a rehabilitation exercise video using both packages.
    
    Args:
        video_path (str): Path to the video file
        
    Returns:
        dict: Analysis results
    """
    print(f"Analyzing video: {video_path}")
    print("=" * 50)
    
    try:
        # Step 1: Extract pose landmarks using deeprehab-pose
        print("Step 1: Extracting pose landmarks...")
        pose_landmarks = extract_landmarks(video_path)
        print(f"Successfully extracted landmarks from {len(pose_landmarks)} frames")
        
        # Step 2: Analyze angles using deeprehab-angles
        print("\nStep 2: Analyzing joint angles...")
        
        # For this example, we'll analyze the first frame
        if pose_landmarks:
            first_frame = pose_landmarks[0]
            print(f"Analyzing first frame with {len(first_frame)} landmarks")
            
            # Convert from deeprehab-pose Landmark to deeprehab-angles Landmark
            angle_landmarks = [
                AngleLandmark(lm.x, lm.y, lm.z, lm.visibility)
                for lm in first_frame
            ]
            
            # Calculate joint angles
            left_knee = knee_angle(angle_landmarks, "left")
            right_knee = knee_angle(angle_landmarks, "right")
            left_shoulder = shoulder_flexion_angle(angle_landmarks, "left")
            right_shoulder = shoulder_flexion_angle(angle_landmarks, "right")
            
            print(f"Left knee angle: {left_knee:.1f}°" if left_knee else "Left knee angle: N/A")
            print(f"Right knee angle: {right_knee:.1f}°" if right_knee else "Right knee angle: N/A")
            print(f"Left shoulder angle: {left_shoulder:.1f}°" if left_shoulder else "Left shoulder angle: N/A")
            print(f"Right shoulder angle: {right_shoulder:.1f}°" if right_shoulder else "Right shoulder angle: N/A")
            
            # Prepare results
            results = {
                "frame_count": len(pose_landmarks),
                "landmarks_per_frame": len(first_frame),
                "angles": {
                    "left_knee": left_knee,
                    "right_knee": right_knee,
                    "left_shoulder": left_shoulder,
                    "right_shoulder": right_shoulder
                }
            }
            
            return results
        else:
            print("No landmarks detected in video")
            return None
            
    except InvalidVideoError as e:
        print(f"Error processing video: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None


def create_sample_video():
    """
    Create a sample video for testing purposes.
    In a real scenario, you would use an actual rehabilitation exercise video.
    """
    print("Creating a sample video for testing...")
    
    # For demonstration purposes, we'll create a simple test
    # In practice, you would use an actual video file
    return None


def main():
    """Main function demonstrating the combined use of both packages."""
    print("DeepRehab Comprehensive Analysis Demo")
    print("=====================================")
    
    # Since we don't have an actual video file, let's demonstrate the workflow
    # with manually created landmarks to show how the packages work together
    
    print("Demonstrating workflow with manually created landmarks...")
    print("=" * 50)
    
    # Create sample landmarks as if they were extracted from a video
    # This simulates what deeprehab-pose would return
    sample_frame_landmarks = []
    for i in range(33):
        # Create basic landmarks with some meaningful positions
        if i == 11:  # Left shoulder
            lm = PoseLandmark(0.0, 1.0, 0.0, 1.0)
        elif i == 13:  # Left elbow
            lm = PoseLandmark(0.0, 0.0, 0.0, 1.0)
        elif i == 15:  # Left wrist
            lm = PoseLandmark(1.0, 0.0, 0.0, 1.0)
        elif i == 23:  # Left hip
            lm = PoseLandmark(0.0, 2.0, 0.0, 1.0)
        elif i == 25:  # Left knee
            lm = PoseLandmark(0.0, 1.0, 0.0, 1.0)
        elif i == 27:  # Left ankle
            lm = PoseLandmark(1.0, 1.0, 0.0, 1.0)
        else:
            lm = PoseLandmark(0.0, 0.0, 0.0, 0.0)  # Default invisible landmark
        sample_frame_landmarks.append(lm)
    
    # Simulate multiple frames
    sample_landmarks = [sample_frame_landmarks for _ in range(10)]
    
    print(f"Simulated extraction of landmarks from {len(sample_landmarks)} frames")
    
    # Now use deeprehab-angles to analyze these landmarks
    if sample_landmarks:
        first_frame = sample_landmarks[0]
        print(f"\nAnalyzing first frame with {len(first_frame)} landmarks")
        
        # Convert from deeprehab-pose Landmark to deeprehab-angles Landmark
        angle_landmarks = [
            AngleLandmark(lm.x, lm.y, lm.z, lm.visibility)
            for lm in first_frame
        ]
        
        # Calculate joint angles
        print("\nJoint Angle Analysis:")
        print("-" * 20)
        left_knee = knee_angle(angle_landmarks, "left")
        right_knee = knee_angle(angle_landmarks, "right")
        left_shoulder = shoulder_flexion_angle(angle_landmarks, "left")
        right_shoulder = shoulder_flexion_angle(angle_landmarks, "right")
        
        print(f"Left knee angle: {left_knee:.1f}°" if left_knee else "Left knee angle: N/A")
        print(f"Right knee angle: {right_knee:.1f}°" if right_knee else "Right knee angle: N/A")
        print(f"Left shoulder angle: {left_shoulder:.1f}°" if left_shoulder else "Left shoulder angle: N/A")
        print(f"Right shoulder angle: {right_shoulder:.1f}°" if right_shoulder else "Right shoulder angle: N/A")
        
        print("\n" + "=" * 50)
        print("Workflow Summary:")
        print("1. deeprehab-pose: Extracts pose landmarks from video")
        print("2. deeprehab-angles: Analyzes joint angles from landmarks")
        print("3. Combined: Provides comprehensive rehabilitation analysis")
        
        # Show how this would work in a real application
        print("\nIn a real application, you would:")
        print("1. Capture or load a rehabilitation exercise video")
        print("2. Use deeprehab-pose to extract body landmarks from each frame")
        print("3. Use deeprehab-angles to calculate joint angles")
        print("4. Track angles over time to analyze exercise performance")
        print("5. Provide feedback based on target angles for rehabilitation")


if __name__ == "__main__":
    main()