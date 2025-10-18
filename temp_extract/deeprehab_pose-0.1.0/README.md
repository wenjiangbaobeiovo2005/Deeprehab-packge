# DeepRehab Pose

This project provides pose estimation capabilities for rehabilitation exercises.

## Project Structure

The project follows a standard Python package structure:
```
deeprehab-pose/
├── README.md
├── pyproject.toml
├── requirements.txt         # Project dependencies
├── dist/                    # Distribution packages
│   ├── deeprehab_pose-0.1.0-py3-none-any.whl
│   └── deeprehab_pose-0.1.0.tar.gz
├── local-packages/          # Local package storage (optional)
└── src/
    └── deeprehab_pose/
        ├── __init__.py
        ├── deeprehab_pose.py
        └── test_pose.py
```

## Installation

### Development Installation
To install the package in development mode:
```bash
pip install -e .
```

### Local Installation from Built Package
To install from the locally built package:
```bash
# First build the package
python -m build

# Install from the dist directory
pip install dist/deeprehab_pose-0.1.0-py3-none-any.whl
```

### Local Installation from Custom Directory
To install from a custom local directory:
```bash
# Copy package to your local directory
cp dist/* /path/to/local/packages/

# Install from that directory
pip install /path/to/local/packages/deeprehab_pose-0.1.0-py3-none-any.whl
```

### Installation from PyPI (once published)
```bash
pip install deeprehab-pose
```

## Web Application Dependencies

For the web application examples, you'll need to install additional dependencies:

```bash
# Install all dependencies including web frameworks
pip install -r requirements.txt
```

Or install them individually:
```bash
# For Flask web app
pip install flask

# For FastAPI web app
pip install fastapi uvicorn python-multipart
```

## Building Distribution Packages

To build the package distributions:
```bash
# Install build tool
pip install build

# Build the package
python -m build
```

This will create both a source distribution (.tar.gz) and a wheel (.whl) in the `dist/` directory.

## Running Web Applications

### Flask Web Application
```bash
python web_app_integration.py
```
Then visit `http://localhost:5000` in your browser.

### FastAPI Web Application
```bash
uvicorn fastapi_integration:main --host 0.0.0.0 --port 8000 --reload
```
Then visit `http://localhost:8000` in your browser.
For API documentation, visit `http://localhost:8000/docs`.

## Usage

```python
from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError

# Extract landmarks from a video
try:
    landmarks = extract_landmarks("path/to/video.mp4")
    # Process landmarks for rehabilitation analysis
    for frame_landmarks in landmarks:
        # Each frame_landmarks is a list of Landmark objects
        for landmark in frame_landmarks:
            print(f"Landmark: x={landmark.x}, y={landmark.y}, z={landmark.z}, visibility={landmark.visibility}")
except InvalidVideoError as e:
    print(f"Error processing video: {e}")
```

## Testing

Run the tests with:
```bash
python -m src.deeprehab_pose.test_pose
```

Or with coverage:
```bash
python -m pytest --cov=deeprehab_pose src/deeprehab_pose/test_pose.py
```