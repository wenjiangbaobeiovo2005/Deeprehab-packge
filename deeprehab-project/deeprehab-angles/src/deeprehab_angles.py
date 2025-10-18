#!/usr/bin/env python3
"""
DeepRehab Angles - Angle calculation functions for rehabilitation exercises.
"""

import math
from typing import List, Tuple, Optional


class Landmark:
    """Represents a body landmark with 3D coordinates."""
    def __init__(self, x: float, y: float, z: float, visibility: float):
        self.x = x
        self.y = y
        self.z = z
        self.visibility = visibility


def _angle_3p(a: Tuple[float, float], b: Tuple[float, float], c: Tuple[float, float]) -> float:
    """
    Calculate the angle formed by three points (a, b, c) where b is the center point.
    
    Args:
        a: First point as (x, y) tuple
        b: Center point as (x, y) tuple
        c: Third point as (x, y) tuple
        
    Returns:
        Angle in degrees (0-180)
    """
    # Calculate vectors
    vector1 = (a[0] - b[0], a[1] - b[1])
    vector2 = (c[0] - b[0], c[1] - b[1])
    
    # Calculate dot product
    dot_product = vector1[0] * vector2[0] + vector1[1] * vector2[1]
    
    # Calculate magnitudes
    magnitude1 = math.sqrt(vector1[0]**2 + vector1[1]**2)
    magnitude2 = math.sqrt(vector2[0]**2 + vector2[1]**2)
    
    # Avoid division by zero
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    
    # Calculate cosine of angle
    cos_angle = dot_product / (magnitude1 * magnitude2)
    
    # Clamp to avoid numerical errors
    cos_angle = max(-1.0, min(1.0, cos_angle))
    
    # Calculate angle in radians and convert to degrees
    angle_rad = math.acos(cos_angle)
    angle_deg = math.degrees(angle_rad)
    
    return angle_deg


def knee_angle(landmarks: List[Landmark], side: str) -> Optional[float]:
    """
    Calculate knee flexion/extension angle.
    
    Args:
        landmarks: List of body landmarks (33 MediaPipe Pose landmarks)
        side: "left" or "right"
        
    Returns:
        Knee angle in degrees (0-180) or None if landmarks are missing
    """
    if len(landmarks) < 33:
        return None
    
    try:
        if side.lower() == "left":
            # Hip (23), knee (25), ankle (27)
            hip = (landmarks[23].x, landmarks[23].y)
            knee = (landmarks[25].x, landmarks[25].y)
            ankle = (landmarks[27].x, landmarks[27].y)
        elif side.lower() == "right":
            # Hip (24), knee (26), ankle (28)
            hip = (landmarks[24].x, landmarks[24].y)
            knee = (landmarks[26].x, landmarks[26].y)
            ankle = (landmarks[28].x, landmarks[28].y)
        else:
            return None
        
        return _angle_3p(hip, knee, ankle)
    except IndexError:
        return None


def shoulder_flexion_angle(landmarks: List[Landmark], side: str) -> Optional[float]:
    """
    Calculate shoulder flexion angle.
    
    Args:
        landmarks: List of body landmarks (33 MediaPipe Pose landmarks)
        side: "left" or "right"
        
    Returns:
        Shoulder flexion angle in degrees (0-180) or None if landmarks are missing
    """
    if len(landmarks) < 33:
        return None
    
    try:
        if side.lower() == "left":
            # Shoulder (11), elbow (13), wrist (15)
            shoulder = (landmarks[11].x, landmarks[11].y)
            elbow = (landmarks[13].x, landmarks[13].y)
            wrist = (landmarks[15].x, landmarks[15].y)
        elif side.lower() == "right":
            # Shoulder (12), elbow (14), wrist (16)
            shoulder = (landmarks[12].x, landmarks[12].y)
            elbow = (landmarks[14].x, landmarks[14].y)
            wrist = (landmarks[16].x, landmarks[16].y)
        else:
            return None
        
        return _angle_3p(shoulder, elbow, wrist)
    except IndexError:
        return None


def shoulder_abduction_angle(landmarks: List[Landmark], side: str) -> Optional[float]:
    """
    Calculate shoulder abduction angle.
    
    Args:
        landmarks: List of body landmarks (33 MediaPipe Pose landmarks)
        side: "left" or "right"
        
    Returns:
        Shoulder abduction angle in degrees (0-180) or None if landmarks are missing
    """
    if len(landmarks) < 33:
        return None
    
    try:
        if side.lower() == "left":
            # Hip (23), shoulder (11), elbow (13)
            hip = (landmarks[23].x, landmarks[23].y)
            shoulder = (landmarks[11].x, landmarks[11].y)
            elbow = (landmarks[13].x, landmarks[13].y)
        elif side.lower() == "right":
            # Hip (24), shoulder (12), elbow (14)
            hip = (landmarks[24].x, landmarks[24].y)
            shoulder = (landmarks[12].x, landmarks[12].y)
            elbow = (landmarks[14].x, landmarks[14].y)
        else:
            return None
        
        return _angle_3p(hip, shoulder, elbow)
    except IndexError:
        return None


def elbow_angle(landmarks: List[Landmark], side: str) -> Optional[float]:
    """
    Calculate elbow flexion/extension angle.
    
    Args:
        landmarks: List of body landmarks (33 MediaPipe Pose landmarks)
        side: "left" or "right"
        
    Returns:
        Elbow angle in degrees (0-180) or None if landmarks are missing
    """
    if len(landmarks) < 33:
        return None
    
    try:
        if side.lower() == "left":
            # Shoulder (11), elbow (13), wrist (15)
            shoulder = (landmarks[11].x, landmarks[11].y)
            elbow = (landmarks[13].x, landmarks[13].y)
            wrist = (landmarks[15].x, landmarks[15].y)
        elif side.lower() == "right":
            # Shoulder (12), elbow (14), wrist (16)
            shoulder = (landmarks[12].x, landmarks[12].y)
            elbow = (landmarks[14].x, landmarks[14].y)
            wrist = (landmarks[16].x, landmarks[16].y)
        else:
            return None
        
        return _angle_3p(shoulder, elbow, wrist)
    except IndexError:
        return None


def hip_angle(landmarks: List[Landmark], side: str) -> Optional[float]:
    """
    Calculate hip flexion/extension angle.
    
    Args:
        landmarks: List of body landmarks (33 MediaPipe Pose landmarks)
        side: "left" or "right"
        
    Returns:
        Hip angle in degrees (0-180) or None if landmarks are missing
    """
    if len(landmarks) < 33:
        return None
    
    try:
        if side.lower() == "left":
            # Shoulder (11), hip (23), knee (25)
            shoulder = (landmarks[11].x, landmarks[11].y)
            hip = (landmarks[23].x, landmarks[23].y)
            knee = (landmarks[25].x, landmarks[25].y)
        elif side.lower() == "right":
            # Shoulder (12), hip (24), knee (26)
            shoulder = (landmarks[12].x, landmarks[12].y)
            hip = (landmarks[24].x, landmarks[24].y)
            knee = (landmarks[26].x, landmarks[26].y)
        else:
            return None
        
        return _angle_3p(shoulder, hip, knee)
    except IndexError:
        return None


def trunk_angle(landmarks: List[Landmark]) -> Optional[float]:
    """
    Calculate trunk inclination angle.
    
    Args:
        landmarks: List of body landmarks (33 MediaPipe Pose landmarks)
        
    Returns:
        Trunk angle in degrees (0-180) or None if landmarks are missing
    """
    if len(landmarks) < 33:
        return None
    
    try:
        # Midpoint between hips (23, 24) as base
        mid_hip_x = (landmarks[23].x + landmarks[24].x) / 2
        mid_hip_y = (landmarks[23].y + landmarks[24].y) / 2
        
        # Midpoint between shoulders (11, 12) as top
        mid_shoulder_x = (landmarks[11].x + landmarks[12].x) / 2
        mid_shoulder_y = (landmarks[11].y + landmarks[12].y) / 2
        
        # Point directly above the hip
        above_hip = (mid_hip_x, mid_hip_y - 1.0)
        hip = (mid_hip_x, mid_hip_y)
        shoulder = (mid_shoulder_x, mid_shoulder_y)
        
        return _angle_3p(above_hip, hip, shoulder)
    except IndexError:
        return None


def calculate_all_angles(landmarks: List[Landmark]) -> dict:
    """
    Calculate all relevant joint angles for rehabilitation assessment.
    
    Args:
        landmarks: List of body landmarks for a single frame
        
    Returns:
        Dictionary containing all calculated angles
    """
    angles = {}
    
    # Calculate angles for both sides
    for side in ["left", "right"]:
        knee = knee_angle(landmarks, side)
        shoulder_flex = shoulder_flexion_angle(landmarks, side)
        shoulder_abd = shoulder_abduction_angle(landmarks, side)
        elbow = elbow_angle(landmarks, side)
        hip = hip_angle(landmarks, side)
        
        angles[f"{side}_knee"] = knee
        angles[f"{side}_shoulder_flexion"] = shoulder_flex
        angles[f"{side}_shoulder_abduction"] = shoulder_abd
        angles[f"{side}_elbow"] = elbow
        angles[f"{side}_hip"] = hip
    
    # Calculate trunk angle
    angles["trunk"] = trunk_angle(landmarks)
    
    return angles