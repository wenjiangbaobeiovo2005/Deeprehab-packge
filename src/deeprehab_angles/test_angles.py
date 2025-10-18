"""Tests for DeepRehab Angles calculation."""

import unittest
import math
from .deeprehab_angles import (
    _angle_3p,
    knee_angle,
    shoulder_flexion_angle,
    Landmark
)


class TestAngleCalculations(unittest.TestCase):
    """Test cases for angle calculation functions."""

    def setUp(self):
        """Set up test fixtures."""
        # Create test landmarks
        self.landmarks = []
        for i in range(33):
            self.landmarks.append(Landmark(0.0, 0.0, 0.0, 1.0))

    def test_angle_3p_90_degrees(self):
        """Test angle calculation for a 90-degree angle."""
        # Create points forming a right angle
        a = (0.0, 1.0)  # Point above center
        b = (0.0, 0.0)  # Center point
        c = (1.0, 0.0)  # Point to the right
        
        angle = _angle_3p(a, b, c)
        
        # Allow for small floating point differences
        self.assertAlmostEqual(angle, 90.0, places=1)

    def test_angle_3p_180_degrees(self):
        """Test angle calculation for a 180-degree angle."""
        # Create points forming a straight line
        a = (-1.0, 0.0)
        b = (0.0, 0.0)
        c = (1.0, 0.0)
        
        angle = _angle_3p(a, b, c)
        
        self.assertAlmostEqual(angle, 180.0, places=1)

    def test_angle_3p_0_degrees(self):
        """Test angle calculation for a 0-degree angle."""
        # Create overlapping points
        a = (1.0, 0.0)
        b = (0.0, 0.0)
        c = (1.0, 0.0)
        
        angle = _angle_3p(a, b, c)
        
        self.assertAlmostEqual(angle, 0.0, places=1)

    def test_knee_angle_right(self):
        """Test right knee angle calculation."""
        # Set up landmarks for a right knee angle of 90 degrees
        self.landmarks[24] = Landmark(0.0, 2.0, 0.0, 1.0)   # Right hip
        self.landmarks[26] = Landmark(0.0, 1.0, 0.0, 1.0)   # Right knee
        self.landmarks[28] = Landmark(1.0, 1.0, 0.0, 1.0)   # Right ankle
        
        angle = knee_angle(self.landmarks, "right")
        
        self.assertIsNotNone(angle)
        self.assertAlmostEqual(angle, 90.0, places=1)

    def test_knee_angle_left(self):
        """Test left knee angle calculation."""
        # Set up landmarks for a left knee angle of 90 degrees
        self.landmarks[23] = Landmark(0.0, 2.0, 0.0, 1.0)   # Left hip
        self.landmarks[25] = Landmark(0.0, 1.0, 0.0, 1.0)   # Left knee
        self.landmarks[27] = Landmark(1.0, 1.0, 0.0, 1.0)   # Left ankle
        
        angle = knee_angle(self.landmarks, "left")
        
        self.assertIsNotNone(angle)
        self.assertAlmostEqual(angle, 90.0, places=1)

    def test_knee_angle_invalid_side(self):
        """Test knee angle calculation with invalid side."""
        angle = knee_angle(self.landmarks, "invalid")
        self.assertIsNone(angle)

    def test_knee_angle_insufficient_landmarks(self):
        """Test knee angle calculation with insufficient landmarks."""
        angle = knee_angle([], "left")
        self.assertIsNone(angle)

    def test_shoulder_flexion_angle_right(self):
        """Test right shoulder flexion angle calculation."""
        # Set up landmarks for a right shoulder angle of 90 degrees
        self.landmarks[12] = Landmark(0.0, 1.0, 0.0, 1.0)   # Right shoulder
        self.landmarks[14] = Landmark(0.0, 0.0, 0.0, 1.0)   # Right elbow
        self.landmarks[16] = Landmark(1.0, 0.0, 0.0, 1.0)   # Right wrist
        
        angle = shoulder_flexion_angle(self.landmarks, "right")
        
        self.assertIsNotNone(angle)
        self.assertAlmostEqual(angle, 90.0, places=1)

    def test_shoulder_flexion_angle_left(self):
        """Test left shoulder flexion angle calculation."""
        # Set up landmarks for a left shoulder angle of 90 degrees
        self.landmarks[11] = Landmark(0.0, 1.0, 0.0, 1.0)   # Left shoulder
        self.landmarks[13] = Landmark(0.0, 0.0, 0.0, 1.0)   # Left elbow
        self.landmarks[15] = Landmark(1.0, 0.0, 0.0, 1.0)   # Left wrist
        
        angle = shoulder_flexion_angle(self.landmarks, "left")
        
        self.assertIsNotNone(angle)
        self.assertAlmostEqual(angle, 90.0, places=1)

    def test_shoulder_flexion_angle_invalid_side(self):
        """Test shoulder flexion angle calculation with invalid side."""
        angle = shoulder_flexion_angle(self.landmarks, "invalid")
        self.assertIsNone(angle)

    def test_shoulder_flexion_angle_insufficient_landmarks(self):
        """Test shoulder flexion angle calculation with insufficient landmarks."""
        angle = shoulder_flexion_angle([], "left")
        self.assertIsNone(angle)


if __name__ == "__main__":
    unittest.main()