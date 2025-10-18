# 如何在新项目中使用 deeprehab-pose 包

## 包的位置信息

您的 `deeprehab-pose` 包已经安装在以下位置：

```
C:\Users\23849\miniconda3\envs\Deeprehab\Lib\site-packages\deeprehab_pose\
```

这是Python默认的包安装目录，所有通过 `pip install` 安装的包都会放在这里。

## 在新项目中使用包

### 方法1：直接导入使用（推荐）

只要您在同一个Python环境（Deeprehab）中工作，您可以直接在任何Python脚本中导入和使用这个包：

```python
from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError

# 使用 extract_landmarks 函数处理视频
try:
    landmarks = extract_landmarks("path/to/your/video.mp4")
    # 处理返回的关键点数据
    for frame_landmarks in landmarks:
        for landmark in frame_landmarks:
            print(f"坐标: ({landmark.x}, {landmark.y}, {landmark.z}), 可见度: {landmark.visibility}")
except InvalidVideoError as e:
    print(f"视频处理错误: {e}")
```

### 方法2：在新项目中重新安装

如果您想在不同的项目或环境中使用这个包，您有以下几种选择：

#### 选项A：从本地包文件安装

1. 确保您有包文件（在 [dist/](file:///C:/Users/23849/deeprehab-pose/dist) 目录中）：
   ```
   deeprehab_pose-0.1.0-py3-none-any.whl
   ```

2. 在新环境中运行：
   ```bash
   pip install C:\path\to\your\deeprehab-pose\dist\deeprehab_pose-0.1.0-py3-none-any.whl
   ```

#### 选项B：复制包文件到其他位置并安装

1. 将包文件复制到方便的位置，例如：
   ```bash
   cp dist/deeprehab_pose-0.1.0-py3-none-any.whl C:\local-packages\
   ```

2. 在任何需要使用该包的环境中安装：
   ```bash
   pip install C:\local-packages\deeprehab_pose-0.1.0-py3-none-any.whl
   ```

## 验证包是否可用

创建一个简单的测试脚本来验证包是否正确安装：

```python
# test_installation.py
try:
    from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError
    print("✅ 包导入成功")
    
    # 测试创建Landmark实例
    landmark = Landmark(x=0.1, y=0.2, z=0.3, visibility=0.9)
    print(f"✅ Landmark创建成功: {landmark}")
    
    print("🎉 包已正确安装并可正常使用")
except ImportError as e:
    print(f"❌ 导入错误: {e}")
except Exception as e:
    print(f"❌ 其他错误: {e}")
```

## 在不同Python环境中使用

如果您有多个Python环境（比如不同的conda环境），您需要在每个环境中单独安装这个包：

```bash
# 激活目标环境
conda activate your_target_environment

# 安装包
pip install C:\path\to\your\deeprehab-pose\dist\deeprehab_pose-0.1.0-py3-none-any.whl
```

## 更新包

如果您修改了源代码并重新构建了包，您可以使用以下命令升级安装：

```bash
pip install --upgrade C:\path\to\your\deeprehab-pose\dist\deeprehab_pose-0.1.0-py3-none-any.whl
```

## 故障排除

### "ModuleNotFoundError" 错误

如果遇到 `ModuleNotFoundError: No module named 'deeprehab_pose'` 错误，请检查：

1. 确认您在正确的Python环境中（Deeprehab）
   ```bash
   conda activate Deeprehab
   ```

2. 确认包已安装
   ```bash
   pip show deeprehab-pose
   ```

3. 检查Python路径
   ```bash
   python -c "import sys; print('\\n'.join(sys.path))"
   ```

### 包版本问题

如果您更新了包但代码没有更新，可能需要强制重新安装：
```bash
pip install --force-reinstall C:\path\to\your\deeprehab-pose\dist\deeprehab_pose-0.1.0-py3-none-any.whl
```