#!/usr/bin/env python3
"""
Example usage of the deeprehab_angles package.
"""

from src.deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark


def main():
    """Demonstrate usage of the deeprehab_angles package."""
    print("DeepRehab Angles Package Usage Example")
    print("=" * 40)
    
    # Create a list of 33 landmarks
    landmarks = [Landmark(0.0, 0.0, 0.0, 1.0) for _ in range(33)]
    
    # Set up landmarks for a left knee angle of 90 degrees
    landmarks[23] = Landmark(0.0, 2.0, 0.0, 1.0)   # Left hip
    landmarks[25] = Landmark(0.0, 1.0, 0.0, 1.0)   # Left knee
    landmarks[27] = Landmark(1.0, 1.0, 0.0, 1.0)   # Left ankle
    
    # Calculate left knee angle
    left_knee = knee_angle(landmarks, "left")
    print(f"Left knee angle: {left_knee:.1f}°")
    
    # Set up landmarks for a right knee angle of 45 degrees
    landmarks[24] = Landmark(0.0, 2.0, 0.0, 1.0)   # Right hip
    landmarks[26] = Landmark(0.0, 1.0, 0.0, 1.0)   # Right knee
    landmarks[28] = Landmark(0.7, 1.7, 0.0, 1.0)   # Right ankle
    
    # Calculate right knee angle
    right_knee = knee_angle(landmarks, "right")
    print(f"Right knee angle: {right_knee:.1f}°")
    
    # Set up landmarks for a left shoulder flexion angle of 90 degrees
    landmarks[11] = Landmark(0.0, 1.0, 0.0, 1.0)   # Left shoulder
    landmarks[13] = Landmark(0.0, 0.0, 0.0, 1.0)   # Left elbow
    landmarks[15] = Landmark(1.0, 0.0, 0.0, 1.0)   # Left wrist
    
    # Calculate left shoulder flexion angle
    left_shoulder = shoulder_flexion_angle(landmarks, "left")
    print(f"Left shoulder flexion angle: {left_shoulder:.1f}°")
    
    # Set up landmarks for a right shoulder flexion angle of 45 degrees
    landmarks[12] = Landmark(0.0, 1.0, 0.0, 1.0)   # Right shoulder
    landmarks[14] = Landmark(0.0, 0.0, 0.0, 1.0)   # Right elbow
    landmarks[16] = Landmark(0.7, 0.3, 0.0, 1.0)   # Right wrist
    
    # Calculate right shoulder flexion angle
    right_shoulder = shoulder_flexion_angle(landmarks, "right")
    print(f"Right shoulder flexion angle: {right_shoulder:.1f}°")
    
    print("\n🎉 All calculations completed successfully!")


if __name__ == "__main__":
    main()