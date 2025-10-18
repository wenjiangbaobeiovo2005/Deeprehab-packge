"""Test script for DeepRehab Pose estimation package."""

import tempfile
import os
from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError
import cv2
import numpy as np


def test_imports():
    """Test that all required objects can be imported."""
    print("Test 1: Import test")
    try:
        # Try to import all required objects
        from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError
        print("✅ Successfully imported extract_landmarks, Landmark, and InvalidVideoError")
        return True
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False


def test_extract_landmarks_with_blank_video():
    """Test extract_landmarks with a blank video file."""
    print("\nTest 2: Extract landmarks from blank video")
    
    # Create a temporary mp4 file
    with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
        temp_video_path = tmp_file.name
    
    try:
        # Create a blank video using OpenCV
        # Video dimensions
        width, height = 640, 480
        fps = 30
        duration = 1  # seconds
        total_frames = fps * duration
        
        # Create video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(temp_video_path, fourcc, fps, (width, height))
        
        # Write blank frames
        for _ in range(total_frames):
            # Create a blank frame (black)
            frame = np.zeros((height, width, 3), dtype=np.uint8)
            out.write(frame)
        
        # Release the video writer
        out.release()
        
        # Test extract_landmarks with the blank video
        result = extract_landmarks(temp_video_path)
        
        # Verify result is a list
        if isinstance(result, list):
            print("✅ extract_landmarks returned a list")
            print(f"   Number of frames processed: {len(result)}")
            return True
        else:
            print(f"❌ extract_landmarks did not return a list. Type: {type(result)}")
            return False
            
    except InvalidVideoError:
        print("✅ InvalidVideoError caught as expected")
        return True
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False
    finally:
        # Clean up temporary file
        if os.path.exists(temp_video_path):
            os.unlink(temp_video_path)
            print("✅ Temporary file cleaned up")


def test_invalid_file():
    """Test extract_landmarks with non-existent file."""
    print("\nTest 3: Invalid file test")
    
    try:
        # Try to process a non-existent file
        extract_landmarks("non_existent_video.mp4")
        print("❌ Should have raised InvalidVideoError")
        return False
    except InvalidVideoError:
        print("✅ InvalidVideoError correctly raised for non-existent file")
        return True
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def test_invalid_extension():
    """Test extract_landmarks with invalid file extension."""
    print("\nTest 4: Invalid extension test")
    
    # Create a temporary file with invalid extension
    with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as tmp_file:
        temp_txt_path = tmp_file.name
    
    try:
        # Try to process a txt file
        extract_landmarks(temp_txt_path)
        print("❌ Should have raised InvalidVideoError")
        return False
    except InvalidVideoError:
        print("✅ InvalidVideoError correctly raised for invalid extension")
        return True
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False
    finally:
        # Clean up temporary file
        if os.path.exists(temp_txt_path):
            os.unlink(temp_txt_path)
            print("✅ Temporary file cleaned up")


def main():
    """Run all tests."""
    print("Running DeepRehab Pose tests...\n")
    
    # Run all tests
    tests = [
        test_imports,
        test_extract_landmarks_with_blank_video,
        test_invalid_file,
        test_invalid_extension
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
            results.append(False)
    
    # Check if all tests passed
    if all(results):
        print("\n✅ All tests passed")
    else:
        print(f"\n❌ {len(results) - sum(results)} out of {len(results)} tests failed")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())