# DeepRehab Angles

Angle calculation functions for rehabilitation exercises.

## Overview

DeepRehab Angles is a Python package that provides functions for calculating joint angles from body landmarks. It's designed to work with pose estimation data for rehabilitation exercise analysis.

## Features

- Calculate joint angles (knee, shoulder)
- Support for both left and right sides of the body
- Compatible with MediaPipe Pose landmark format
- Only uses Python built-in modules (math)
- Easy to integrate into rehabilitation applications

## Installation

To install the package in development mode:
```bash
pip install -e .
```

To install from source:
```bash
python -m build
pip install dist/deeprehab_angles-0.1.0-py3-none-any.whl
```

## Usage

```python
from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark

# Create a list of landmarks (typically from MediaPipe Pose)
landmarks = [Landmark(x, y, z, visibility) for _ in range(33)]

# Set specific landmarks for testing
landmarks[23] = Landmark(0.0, 2.0, 0.0, 1.0)  # Left hip
landmarks[25] = Landmark(0.0, 1.0, 0.0, 1.0)  # Left knee
landmarks[27] = Landmark(1.0, 1.0, 0.0, 1.0)  # Left ankle

# Calculate left knee angle
knee_angle_left = knee_angle(landmarks, "left")
print(f"Left knee angle: {knee_angle_left:.1f}°")

# Set specific landmarks for shoulder
landmarks[12] = Landmark(0.0, 1.0, 0.0, 1.0)  # Right shoulder
landmarks[14] = Landmark(0.0, 0.0, 0.0, 1.0)  # Right elbow
landmarks[16] = Landmark(1.0, 0.0, 0.0, 1.0)  # Right wrist

# Calculate right shoulder flexion angle
shoulder_angle_right = shoulder_flexion_angle(landmarks, "right")
print(f"Right shoulder flexion angle: {shoulder_angle_right:.1f}°")
```

## API

### Main Functions

- `knee_angle(landmarks, side)` - Calculate knee flexion/extension angle
- `shoulder_flexion_angle(landmarks, side)` - Calculate shoulder flexion angle
- `_angle_3p(a, b, c)` - Calculate angle formed by three points

### Data Classes

- `Landmark` - Represents a body landmark with x, y, z coordinates and visibility

## Testing

Run the tests with:
```bash
python -m pytest src/deeprehab_angles/test_angles.py
```

## License

MIT

# DeepRehab Pose Estimation and Angle Analysis

DeepRehab is a comprehensive solution for rehabilitation exercise analysis, consisting of two independent Python packages:

1. **deeprehab-pose** - Extracts body landmarks from rehabilitation exercise videos
2. **deeprehab-angles** - Calculates joint angles from pose landmarks

## Project Structure

```
deeprehab-pose/
├── deeprehab-project/          # Organized package structure
│   ├── deeprehab-pose/         # Pose estimation package
│   └── deeprehab-angles/       # Angle calculation package
├── dist/                       # Built package distributions
├── docs/                       # Documentation files
├── examples/                   # Example usage scripts
└── tests/                      # Test scripts
```

## Packages

### deeprehab-pose

Extracts 33 body landmarks from each frame of a video using MediaPipe Pose.

Key features:
- Video processing and landmark extraction
- Error handling for invalid videos
- Integration with MediaPipe for accurate pose detection

### deeprehab-angles

Calculates joint angles from body landmarks for rehabilitation analysis.

Key features:
- Knee angle calculation (flexion/extension)
- Shoulder angle calculation (flexion)
- Support for both left and right sides
- Only uses Python built-in modules

## Installation

Both packages can be installed independently:

```bash
# Install from built distributions
pip install dist/deeprehab_pose-0.1.0-py3-none-any.whl
pip install dist/deeprehab_angles-0.1.0-py3-none-any.whl

# Or install in development mode (from package directories)
cd deeprehab-project/deeprehab-pose
pip install -e .

cd deeprehab-project/deeprehab-angles
pip install -e .
```

## Usage

```python
# Using deeprehab-pose
from deeprehab_pose import extract_landmarks
landmarks = extract_landmarks("exercise_video.mp4")

# Using deeprehab-angles
from deeprehab_angles import knee_angle, shoulder_flexion_angle
knee_angle_result = knee_angle(landmarks[0], "left")
shoulder_angle_result = shoulder_flexion_angle(landmarks[0], "right")
```

## Documentation

See the [docs](docs/) directory for detailed documentation on each package:
- [Package usage guide](docs/using_the_package.md)
- [Angles package usage](docs/angles_package_usage.md)
- [Web application integration](docs/web_app_usage.md)

## Examples

See the [examples](examples/) directory for usage examples:
- [Basic usage](example_usage.py)
- [Combined package usage](combined_example.py)
- [Web application integration](web_app_integration.py)

## Testing

Run tests with:
```bash
python -m pytest tests/
```

## Building Packages

To build the packages:
```bash
cd deeprehab-project/deeprehab-pose
python -m build

cd deeprehab-project/deeprehab-angles
python -m build
```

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