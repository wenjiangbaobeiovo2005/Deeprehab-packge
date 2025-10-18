# 在Web应用中使用 deeprehab-pose 包

## 概述

`deeprehab-pose` 包可以轻松集成到Web应用中，为康复训练提供姿态分析功能。本文档展示了如何在基于Python的Web框架中使用该包。

## 支持的Web框架

我们提供了两个示例实现：

1. **Flask版本** - 使用经典的Flask框架
2. **FastAPI版本** - 使用现代化的FastAPI框架

## Flask 集成示例

### 安装依赖

```bash
pip install flask
```

### 运行Flask应用

```bash
python web_app_integration.py
```

### Flask应用功能

1. **Web界面** - 提供文件上传表单
2. **API端点** - `/api/analyze` 用于程序化访问
3. **错误处理** - 适当的错误消息和HTTP状态码

## FastAPI 集成示例

### 安装依赖

```bash
pip install fastapi uvicorn python-multipart
```

### 运行FastAPI应用

```bash
uvicorn fastapi_integration:main --host 0.0.0.0 --port 8000 --reload
```

### FastAPI应用功能

1. **自动生成API文档** - 访问 `http://localhost:8000/docs`
2. **交互式API测试** - 在文档页面直接测试API
3. **类型检查和验证** - 内置数据验证
4. **现代化异步支持** - 支持异步处理

## 在现有Web应用中集成

### 1. 确保包已安装

```bash
pip install dist/deeprehab_pose-0.1.0-py3-none-any.whl
```

### 2. 在您的Web应用中导入

```python
from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError
```

### 3. 处理视频上传和分析

```python
import tempfile
import os
from deeprehab_pose import extract_landmarks, InvalidVideoError

async def analyze_rehab_video(video_file):
    """分析康复训练视频"""
    try:
        # 创建临时文件保存上传的视频
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
        content = await video_file.read()
        temp_file.write(content)
        temp_file.close()
        
        # 使用deeprehab_pose处理视频
        landmarks = extract_landmarks(temp_file.name)
        
        # 处理结果
        result = process_landmarks_for_rehab(landmarks)
        
        # 清理临时文件
        os.unlink(temp_file.name)
        
        return result
        
    except InvalidVideoError as e:
        raise ValueError(f"无效的视频文件: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"处理视频时出错: {str(e)}")
    finally:
        # 确保临时文件被清理
        if 'temp_file' in locals():
            os.unlink(temp_file.name)

def process_landmarks_for_rehab(landmarks):
    """处理关键点数据用于康复分析"""
    # 在这里实现您的康复分析逻辑
    frame_count = len(landmarks)
    total_landmarks = sum(len(frame) for frame in landmarks)
    
    return {
        "frame_count": frame_count,
        "total_landmarks": total_landmarks,
        "avg_landmarks_per_frame": total_landmarks / frame_count if frame_count > 0 else 0
    }
```

## 性能和安全性考虑

### 1. 文件处理

- 始终使用临时文件处理上传的视频
- 处理完成后立即删除临时文件
- 限制上传文件大小以防止资源耗尽

### 2. 异常处理

- 妥善处理 `InvalidVideoError` 异常
- 为其他潜在错误提供适当的错误消息

### 3. 异步处理

对于大型视频文件，考虑使用后台任务队列（如 Celery）来处理视频分析，避免阻塞Web请求。

## Docker部署示例

如果需要容器化部署，可以创建以下 Dockerfile：

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# 复制包文件并安装
COPY dist/deeprehab_pose-0.1.0-py3-none-any.whl .
RUN pip install deeprehab_pose-0.1.0-py3-none-any.whl

# 安装Web框架
RUN pip install fastapi uvicorn

# 复制应用代码
COPY fastapi_integration.py .

# 暴露端口
EXPOSE 8000

# 运行应用
CMD ["uvicorn", "fastapi_integration:create_app", "--host", "0.0.0.0", "--port", "8000"]
```

## 监控和日志

在生产环境中，建议添加适当的日志记录和监控：

```python
import logging

logger = logging.getLogger(__name__)

def analyze_video_with_logging(video_path):
    """带日志记录的视频分析"""
    try:
        logger.info(f"开始处理视频: {video_path}")
        landmarks = extract_landmarks(video_path)
        logger.info(f"成功处理视频，共 {len(landmarks)} 帧")
        return landmarks
    except InvalidVideoError as e:
        logger.error(f"无效视频文件: {video_path}, 错误: {e}")
        raise
    except Exception as e:
        logger.error(f"处理视频时发生未知错误: {video_path}, 错误: {e}")
        raise
```

## 扩展功能建议

1. **进度跟踪** - 对于大型视频，实现进度更新机制
2. **缓存结果** - 缓存已处理视频的结果以提高性能
3. **用户认证** - 添加用户认证和授权机制
4. **数据存储** - 将分析结果存储到数据库中
5. **报告生成** - 生成康复训练进度报告