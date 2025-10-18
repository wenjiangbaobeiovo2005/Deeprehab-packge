#!/usr/bin/env python3
"""
Test script to verify that web dependencies are properly installed.
"""

def test_flask():
    """Test Flask installation."""
    print("Testing Flask installation...")
    try:
        import flask
        from flask import Flask
        print(f"✅ Flask version {flask.__version__} imported successfully")
        app = Flask(__name__)
        print("✅ Flask app created successfully")
        return True
    except Exception as e:
        print(f"❌ Flask test failed: {e}")
        return False

def test_fastapi():
    """Test FastAPI installation."""
    print("Testing FastAPI installation...")
    try:
        import fastapi
        from fastapi import FastAPI
        print(f"✅ FastAPI version {fastapi.__version__} imported successfully")
        app = FastAPI()
        print("✅ FastAPI app created successfully")
        return True
    except Exception as e:
        print(f"❌ FastAPI test failed: {e}")
        return False

def test_uvicorn():
    """Test Uvicorn installation."""
    print("Testing Uvicorn installation...")
    try:
        import uvicorn
        print(f"✅ Uvicorn version {uvicorn.__version__} imported successfully")
        return True
    except Exception as e:
        print(f"❌ Uvicorn test failed: {e}")
        return False

def test_multipart():
    """Test python-multipart installation."""
    print("Testing python-multipart installation...")
    try:
        import multipart
        print("✅ python-multipart imported successfully")
        return True
    except Exception as e:
        print(f"❌ python-multipart test failed: {e}")
        return False

def test_deeprehab_pose():
    """Test deeprehab_pose package."""
    print("Testing deeprehab_pose package...")
    try:
        from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError
        print("✅ deeprehab_pose components imported successfully")
        
        # Test Landmark creation
        landmark = Landmark(x=1.0, y=2.0, z=3.0, visibility=0.9)
        print(f"✅ Landmark creation successful: {landmark}")
        return True
    except Exception as e:
        print(f"❌ deeprehab_pose test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 Testing Web Application Dependencies")
    print("=" * 40)
    
    tests = [
        test_flask,
        test_fastapi,
        test_uvicorn,
        test_multipart,
        test_deeprehab_pose
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
            results.append(False)
    
    print("\n" + "=" * 40)
    if all(results):
        print("🎉 All tests passed! Web dependencies are properly installed.")
        print("\nYou can now run either of the web applications:")
        print("  Flask app:    python web_app_integration.py")
        print("  FastAPI app:  uvicorn fastapi_integration:main --host 0.0.0.0 --port 8000 --reload")
    else:
        print(f"❌ {len(results) - sum(results)} out of {len(results)} tests failed")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())