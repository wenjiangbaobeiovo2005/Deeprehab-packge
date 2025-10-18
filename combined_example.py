#!/usr/bin/env python3
"""
Combined example showing how to use both deeprehab-pose and deeprehab-angles packages.
"""

import tempfile
import os

def demonstrate_combined_usage():
    """Demonstrate how to use both packages together."""
    print("DeepRehab Combined Usage Example")
    print("=" * 35)
    
    # Step 1: Use deeprehab-pose to extract landmarks from a video
    print("Step 1: Using deeprehab-pose to extract landmarks")
    try:
        from deeprehab_pose import extract_landmarks, InvalidVideoError
        
        # For this example, we'll create a temporary blank video file
        # In a real scenario, you would use an actual rehabilitation exercise video
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_video:
            tmp_video_path = tmp_video.name
            
        # Create a minimal valid MP4 file (this is a simplified example)
        with open(tmp_video_path, 'wb') as f:
            # Write a minimal MP4 header
            f.write(b'\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00mp42iso6')
            f.write(b'\x00\x00\x00\x08mdat')
        
        # Extract landmarks from the video
        try:
            landmarks = extract_landmarks(tmp_video_path)
            print(f"✅ Successfully extracted landmarks from {len(landmarks)} frames")
            
            # Clean up temporary file
            os.unlink(tmp_video_path)
            
        except InvalidVideoError as e:
            print(f"ℹ️  Expected error for blank video: {e}")
            # Clean up temporary file
            os.unlink(tmp_video_path)
            landmarks = []  # Continue with empty list for demonstration
            
    except Exception as e:
        print(f"❌ Error in pose extraction: {e}")
        return
    
    # Step 2: Use deeprehab-angles to analyze joint angles
    print("\nStep 2: Using deeprehab-angles to analyze joint angles")
    try:
        from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark
        
        # If we had real landmarks, we would analyze them
        # For this example, we'll create sample landmarks
        if not landmarks:
            print("ℹ️  Creating sample landmarks for demonstration")
            # Create sample landmarks for one frame
            sample_landmarks = [Landmark(0.0, 0.0, 0.0, 0.0) for _ in range(33)]
            
            # Set specific points for a 90-degree left knee angle
            sample_landmarks[23] = Landmark(0.0, 2.0, 0.0, 1.0)  # Left hip
            sample_landmarks[25] = Landmark(0.0, 1.0, 0.0, 1.0)  # Left knee
            sample_landmarks[27] = Landmark(1.0, 1.0, 0.0, 1.0)  # Left ankle
            
            # Set specific points for a 90-degree left shoulder angle
            sample_landmarks[11] = Landmark(0.0, 1.0, 0.0, 1.0)  # Left shoulder
            sample_landmarks[13] = Landmark(0.0, 0.0, 0.0, 1.0)  # Left elbow
            sample_landmarks[15] = Landmark(1.0, 0.0, 0.0, 1.0)  # Left wrist
            
            landmarks = [sample_landmarks]  # Simulate one frame of landmarks
        
        # Analyze the first frame
        if landmarks:
            first_frame = landmarks[0]
            print(f"✅ Analyzing {len(first_frame)} landmarks")
            
            # Calculate joint angles
            left_knee = knee_angle(first_frame, "left")
            right_knee = knee_angle(first_frame, "right")
            left_shoulder = shoulder_flexion_angle(first_frame, "left")
            right_shoulder = shoulder_flexion_angle(first_frame, "right")
            
            print(f"Left knee angle: {left_knee:.1f}°" if left_knee else "Left knee angle: N/A")
            print(f"Right knee angle: {right_knee:.1f}°" if right_knee else "Right knee angle: N/A")
            print(f"Left shoulder angle: {left_shoulder:.1f}°" if left_shoulder else "Left shoulder angle: N/A")
            print(f"Right shoulder angle: {right_shoulder:.1f}°" if right_shoulder else "Right shoulder angle: N/A")
        
        print("✅ Angle analysis completed")
        
    except Exception as e:
        print(f"❌ Error in angle analysis: {e}")
        return
    
    # Step 3: Show how this would work in a complete workflow
    print("\nStep 3: Complete workflow demonstration")
    print("-" * 40)
    print("In a real rehabilitation application, you would:")
    print("1. Record a patient performing an exercise")
    print("2. Use deeprehab-pose to extract body landmarks from the video")
    print("3. Use deeprehab-angles to calculate joint angles for analysis")
    print("4. Track angles over time to monitor progress")
    print("5. Compare with target angles to provide feedback")
    
    print("\n🎉 Combined usage example completed successfully!")


def main():
    """Main function."""
    demonstrate_combined_usage()


if __name__ == "__main__":
    main()