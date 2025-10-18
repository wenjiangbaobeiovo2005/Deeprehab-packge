#!/usr/bin/env python3
"""
Test script to verify the local installation of deeprehab-pose package.
"""

def test_local_install():
    """Test that the package can be imported and used."""
    print("Testing deeprehab-pose package installation...")
    
    try:
        # Import the main components
        from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError
        print("✅ Successfully imported all components")
        
        # Check types
        import inspect
        print(f"✅ extract_landmarks is a {type(extract_landmarks)}")
        print(f"✅ Landmark is a {type(Landmark)}")
        print(f"✅ InvalidVideoError is a {type(InvalidVideoError)}")
        
        # Test Landmark instantiation
        landmark = Landmark(x=1.0, y=2.0, z=3.0, visibility=0.9)
        print(f"✅ Created Landmark instance: {landmark}")
        
        print("\n🎉 All tests passed! The package is correctly installed and working.")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_local_install()