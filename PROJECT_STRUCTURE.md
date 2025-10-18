# DeepRehab Project Structure

## Overview

This document describes the organized structure of the DeepRehab project, which contains two separate packages for rehabilitation analysis:

1. **deeprehab-pose** - Pose estimation from video files
2. **deeprehab-angles** - Joint angle calculation from pose landmarks

## Current Directory Structure

```
deeprehab-pose/                          # Main project directory
├── deeprehab-project/                  # Organized package structure
│   ├── deeprehab-pose/                 # Pose estimation package
│   │   ├── README.md                   # Package documentation
│   │   ├── pyproject.toml              # Package configuration
│   │   └── src/                        # Source code
│   │       └── deeprehab_pose/         # Package module
│   │           ├── __init__.py         # Package initialization
│   │           ├── deeprehab_pose.py   # Main implementation
│   │           └── test_pose.py        # Unit tests
│   └── deeprehab-angles/               # Angle calculation package
│       ├── README.md                   # Package documentation
│       ├── pyproject.toml              # Package configuration
│       └── src/                        # Source code
│           └── deeprehab_angles/       # Package module
│               ├── __init__.py         # Package initialization
│               ├── deeprehab_angles.py # Main implementation
│               └── test_angles.py      # Unit tests
├── dist/                               # Built package distributions
│   ├── deeprehab_angles-0.1.0-py3-none-any.whl
│   ├── deeprehab_angles-0.1.0.tar.gz
│   ├── deeprehab_pose-0.1.0-py3-none-any.whl
│   └── deeprehab_pose-0.1.0.tar.gz
├── src/                                # Original source code (legacy)
│   └── deeprehab_angles/               # Angles package source
└── temp_extract/                       # Temporary extraction directory
    └── deeprehab_pose-0.1.0/           # Pose package source
```

## Working with the Packages

### Building Packages

To build either package, navigate to its directory and run:

```bash
# For deeprehab-pose
cd deeprehab-project/deeprehab-pose
python -m build

# For deeprehab-angles
cd deeprehab-project/deeprehab-angles
python -m build
```

### Installing Packages

To install either package in development mode:

```bash
# For deeprehab-pose
cd deeprehab-project/deeprehab-pose
pip install -e .

# For deeprehab-angles
cd deeprehab-project/deeprehab-angles
pip install -e .
```

### Running Tests

To run tests for each package:

```bash
# For deeprehab-pose
cd deeprehab-project/deeprehab-pose
python -m pytest src/deeprehab_pose/test_pose.py -v

# For deeprehab-angles
cd deeprehab-project/deeprehab-angles
python -m pytest src/deeprehab_angles/test_angles.py -v
```

## Package Descriptions

### deeprehab-pose

This package provides pose estimation capabilities for rehabilitation exercises. It uses MediaPipe to detect body landmarks in video files.

Key components:
- `extract_landmarks(video_path)`: Extracts 33 body landmarks from each frame of a video
- `Landmark`: Data class representing a body landmark (x, y, z, visibility)
- `InvalidVideoError`: Exception raised for invalid video files

### deeprehab-angles

This package provides functions for calculating joint angles from body landmarks. It's designed to work with pose estimation data for rehabilitation exercise analysis.

Key components:
- `knee_angle(landmarks, side)`: Calculate knee flexion/extension angle
- `shoulder_flexion_angle(landmarks, side)`: Calculate shoulder flexion angle
- `_angle_3p(a, b, c)`: Calculate angle formed by three points
- `Landmark`: Data class representing a body landmark (x, y, z, visibility)

## Using Both Packages Together

In a Python script, you can use both packages:

```python
# Import from both packages
from deeprehab_pose import extract_landmarks, InvalidVideoError, Landmark as PoseLandmark
from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark as AngleLandmark

# Extract pose landmarks from a video
landmarks = extract_landmarks("path/to/video.mp4")

# Convert and analyze angles
if landmarks:
    first_frame = landmarks[0]
    # Convert to format expected by deeprehab-angles
    angle_landmarks = [
        AngleLandmark(lm.x, lm.y, lm.z, lm.visibility)
        for lm in first_frame
    ]
    
    # Calculate joint angles
    left_knee = knee_angle(angle_landmarks, "left")
    right_shoulder = shoulder_flexion_angle(angle_landmarks, "right")
```

## Benefits of This Structure

1. **Separation of Concerns**: Each package has a single, well-defined purpose
2. **Independent Development**: Packages can be developed, tested, and released independently
3. **Modularity**: Users can install only the packages they need
4. **Maintainability**: Changes to one package don't directly affect the other
5. **Clear Dependencies**: Each package specifies only the dependencies it actually needs

This structure makes it easier to maintain and extend the DeepRehab project as new features are added.