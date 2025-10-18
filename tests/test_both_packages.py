#!/usr/bin/env python3
"""
Test script to verify both deeprehab-pose and deeprehab-angles packages are working correctly.
"""

def test_deeprehab_pose():
    """Test the deeprehab-pose package."""
    print("Testing deeprehab-pose package...")
    try:
        from deeprehab_pose import extract_landmarks, InvalidVideoError, Landmark
        print("✅ deeprehab-pose imports successful")
        
        # Test Landmark creation
        landmark = Landmark(x=0.5, y=0.3, z=0.1, visibility=0.9)
        print(f"✅ Landmark creation successful: {landmark}")
        
        print("✅ deeprehab-pose package is working correctly\n")
        return True
    except Exception as e:
        print(f"❌ deeprehab-pose test failed: {e}\n")
        return False


def test_deeprehab_angles():
    """Test the deeprehab-angles package."""
    print("Testing deeprehab-angles package...")
    try:
        from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark, _angle_3p
        print("✅ deeprehab-angles imports successful")
        
        # Test _angle_3p function
        point_a = (0.0, 1.0)
        point_b = (0.0, 0.0)
        point_c = (1.0, 0.0)
        angle = _angle_3p(point_a, point_b, point_c)
        print(f"✅ _angle_3p function working: {angle:.1f}°")
        
        # Test Landmark creation
        landmark = Landmark(x=0.5, y=0.3, z=0.1, visibility=0.9)
        print(f"✅ Landmark creation successful: {landmark}")
        
        # Test knee_angle function with sample data
        landmarks = [Landmark(0.0, 0.0, 0.0, 1.0) for _ in range(33)]
        landmarks[23] = Landmark(0.0, 2.0, 0.0, 1.0)  # Left hip
        landmarks[25] = Landmark(0.0, 1.0, 0.0, 1.0)  # Left knee
        landmarks[27] = Landmark(1.0, 1.0, 0.0, 1.0)  # Left ankle
        knee_angle_result = knee_angle(landmarks, "left")
        print(f"✅ knee_angle function working: {knee_angle_result:.1f}°")
        
        print("✅ deeprehab-angles package is working correctly\n")
        return True
    except Exception as e:
        print(f"❌ deeprehab-angles test failed: {e}\n")
        return False


def test_packages_together():
    """Test using both packages together."""
    print("Testing both packages together...")
    try:
        from deeprehab_pose import Landmark as PoseLandmark
        from deeprehab_angles import Landmark as AngleLandmark, knee_angle
        
        # Simulate data from deeprehab-pose being used by deeprehab-angles
        pose_landmarks = [PoseLandmark(0.0, 0.0, 0.0, 1.0) for _ in range(33)]
        pose_landmarks[23] = PoseLandmark(0.0, 2.0, 0.0, 1.0)  # Left hip
        pose_landmarks[25] = PoseLandmark(0.0, 1.0, 0.0, 1.0)  # Left knee
        pose_landmarks[27] = PoseLandmark(1.0, 1.0, 0.0, 1.0)  # Left ankle
        
        # Convert from PoseLandmark to AngleLandmark
        angle_landmarks = [
            AngleLandmark(lm.x, lm.y, lm.z, lm.visibility)
            for lm in pose_landmarks
        ]
        
        # Use with deeprehab-angles
        knee_angle_result = knee_angle(angle_landmarks, "left")
        print(f"✅ Packages work together: knee angle = {knee_angle_result:.1f}°")
        
        print("✅ Both packages work together correctly\n")
        return True
    except Exception as e:
        print(f"❌ Combined test failed: {e}\n")
        return False


def main():
    """Run all tests."""
    print("DeepRehab Packages Test Suite")
    print("=" * 30)
    
    results = []
    results.append(test_deeprehab_pose())
    results.append(test_deeprehab_angles())
    results.append(test_packages_together())
    
    print("Test Summary")
    print("=" * 15)
    if all(results):
        print("🎉 All tests passed! Both packages are working correctly.")
    else:
        print("❌ Some tests failed. Please check the output above.")
        print(f"Results: {results}")


if __name__ == "__main__":
    main()