#!/usr/bin/env python3
"""
Demonstration of how to use the deeprehab-angles package.
"""

# Import functions from the package
from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark, _angle_3p


def main():
    """Demonstrate usage of the deeprehab-angles package."""
    print("DeepRehab Angles Package Usage Demonstration")
    print("=" * 45)
    
    # Method 1: Using the specific joint angle functions
    
    # Create a list of 33 landmarks (normally obtained from MediaPipe Pose)
    landmarks = [Landmark(0.0, 0.0, 0.0, 1.0) for _ in range(33)]
    
    # Set up landmarks for knee angle calculation
    # Left knee: hip(23)-knee(25)-ankle(27)
    landmarks[23] = Landmark(0.0, 2.0, 0.0, 1.0)   # Left hip
    landmarks[25] = Landmark(0.0, 1.0, 0.0, 1.0)   # Left knee
    landmarks[27] = Landmark(1.0, 1.0, 0.0, 1.0)   # Left ankle
    
    # Calculate left knee angle
    left_knee = knee_angle(landmarks, "left")
    print(f"Left knee angle: {left_knee:.1f}°")
    
    # Right knee: hip(24)-knee(26)-ankle(28)
    landmarks[24] = Landmark(0.0, 2.0, 0.0, 1.0)   # Right hip
    landmarks[26] = Landmark(0.0, 1.0, 0.0, 1.0)   # Right knee
    landmarks[28] = Landmark(0.5, 1.5, 0.0, 1.0)   # Right ankle
    
    # Calculate right knee angle
    right_knee = knee_angle(landmarks, "right")
    print(f"Right knee angle: {right_knee:.1f}°")
    
    # Set up landmarks for shoulder flexion angle
    # Left shoulder: shoulder(11)-elbow(13)-wrist(15)
    landmarks[11] = Landmark(0.0, 1.0, 0.0, 1.0)   # Left shoulder
    landmarks[13] = Landmark(0.0, 0.0, 0.0, 1.0)   # Left elbow
    landmarks[15] = Landmark(1.0, 0.0, 0.0, 1.0)   # Left wrist
    
    # Calculate left shoulder flexion angle
    left_shoulder = shoulder_flexion_angle(landmarks, "left")
    print(f"Left shoulder flexion angle: {left_shoulder:.1f}°")
    
    # Right shoulder: shoulder(12)-elbow(14)-wrist(16)
    landmarks[12] = Landmark(0.0, 1.0, 0.0, 1.0)   # Right shoulder
    landmarks[14] = Landmark(0.0, 0.0, 0.0, 1.0)   # Right elbow
    landmarks[16] = Landmark(0.7, 0.3, 0.0, 1.0)   # Right wrist
    
    # Calculate right shoulder flexion angle
    right_shoulder = shoulder_flexion_angle(landmarks, "right")
    print(f"Right shoulder flexion angle: {right_shoulder:.1f}°")
    
    print("\n" + "-" * 45)
    
    # Method 2: Using the low-level _angle_3p function directly
    
    print("Using the low-level _angle_3p function:")
    
    # Calculate angle with direct point tuples (x, y)
    point_a = (0.0, 1.0)  # Point above center
    point_b = (0.0, 0.0)  # Center point
    point_c = (1.0, 0.0)  # Point to the right
    
    direct_angle = _angle_3p(point_a, point_b, point_c)
    print(f"Angle formed by points {point_a}, {point_b}, {point_c}: {direct_angle:.1f}°")
    
    print("\n" + "=" * 45)
    print("Package location:")
    print("The package is installed at:")
    print("C:\\Users\\23849\\miniconda3\\envs\\Deeprehab\\Lib\\site-packages\\deeprehab_angles")
    print("\n🎉 All demonstrations completed successfully!")


if __name__ == "__main__":
    main()