"""Module for extracting human body landmarks from videos for rehabilitation purposes."""

# 导入所需的标准库和第三方库
import os
from typing import List
from dataclasses import dataclass
import cv2
import mediapipe as mp


@dataclass
class Landmark:
    """Represents a single landmark with x, y, z coordinates and visibility."""
    x: float
    y: float
    z: float
    visibility: float


class InvalidVideoError(Exception):
    """Exception raised when video file is invalid or unsupported."""
    pass


def extract_landmarks(video_path: str) -> List[List[Landmark]]:
    """
    Extract human body landmarks from a video file.
    
    Args:
        video_path (str): Path to the video file
        
    Returns:
        List[List[Landmark]]: A list of landmarks for each frame in the video
        
    Raises:
        InvalidVideoError: If video file doesn't exist or has unsupported extension
    """
    # 检查视频文件是否存在
    if not os.path.exists(video_path):
        raise InvalidVideoError(f"Video file does not exist: {video_path}")
    
    # 检查文件扩展名是否为支持的格式 (.mp4 或 .avi)
    _, ext = os.path.splitext(video_path)
    if ext.lower() not in ['.mp4', '.avi']:
        raise InvalidVideoError(f"Unsupported video format: {ext}. Supported formats are .mp4 and .avi")
    
    # 初始化MediaPipe Pose解决方案
    mp_pose = mp.solutions.pose
    pose = mp_pose.Pose(
        static_image_mode=False,  # 使用视频模式而非静态图片模式
        model_complexity=1,       # 模型复杂度，影响精度和速度的平衡
        enable_segmentation=False,  # 不需要分割功能
        min_detection_confidence=0.5,    # 最小检测置信度
        min_tracking_confidence=0.5       # 最小追踪置信度
    )
    
    # 创建视频捕获对象
    cap = cv2.VideoCapture(video_path)
    
    # 存储所有帧的关键点数据
    all_landmarks = []
    
    # 循环处理视频的每一帧
    while cap.isOpened():
        # 读取视频帧
        success, image = cap.read()
        if not success:
            # 视频结束或读取失败时退出循环
            break
        
        # 将BGR图像转换为RGB格式（MediaPipe要求）
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        # 设置图像为不可变以提高性能
        image_rgb.flags.writeable = False
        
        # 处理图像并获取姿态检测结果
        results = pose.process(image_rgb)
        
        # 如果检测到人体姿态，则提取关键点
        if results.pose_landmarks:
            # 提取该帧的所有33个关键点
            frame_landmarks = []
            for landmark in results.pose_landmarks.landmark:
                # 创建Landmark对象存储关键点信息
                lm = Landmark(
                    x=landmark.x,           # 归一化x坐标
                    y=landmark.y,           # 归一化y坐标
                    z=landmark.z,           # 归一化z坐标
                    visibility=landmark.visibility  # 关键点可见性置信度
                )
                frame_landmarks.append(lm)
            
            # 将该帧的关键点添加到总列表中
            all_landmarks.append(frame_landmarks)
        else:
            # 如果未检测到姿态，在结果中添加空列表
            all_landmarks.append([])
    
    # 释放视频捕获资源
    cap.release()
    # 释放MediaPipe Pose资源
    pose.close()
    
    # 返回所有帧的关键点数据
    return all_landmarks