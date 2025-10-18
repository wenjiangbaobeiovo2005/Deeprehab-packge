# DeepRehab Angles 包使用说明

## 包的位置

`deeprehab-angles` 包安装在 Python 环境的标准包目录中：

```
C:\Users\23849\miniconda3\envs\Deeprehab\Lib\site-packages\deeprehab_angles
```

您可以通过以下命令查看包的详细信息：

```bash
pip show deeprehab-angles
```

## 安装包

如果您还没有安装包，可以通过以下方式安装：

```bash
# 从本地构建的 wheel 文件安装
pip install dist/deeprehab_angles-0.1.0-py3-none-any.whl

# 或者以开发模式安装（如果您在项目目录中）
pip install -e .
```

## 包的功能

`deeprehab-angles` 包提供了用于康复训练中关节角度计算的功能：

1. **[_angle_3p(a, b, c)](file:///C:/Users/23849/deeprehab-pose/src/deeprehab_angles/deeprehab_angles.py#L19-L46)** - 计算由三个点形成的角度
2. **[knee_angle(landmarks, side)](file:///C:/Users/23849/deeprehab-pose/src/deeprehab_angles/deeprehab_angles.py#L55-L80)** - 计算膝关节屈伸角度
3. **[shoulder_flexion_angle(landmarks, side)](file:///C:/Users/23849/deeprehab-pose/src/deeprehab_angles/deeprehab_angles.py#L83-L108)** - 计算肩关节屈曲角度
4. **[Landmark](file:///C:/Users/23849/deeprehab-pose/src/deeprehab_angles/deeprehab_angles.py#L10-L16)** - 表示身体关键点的数据类

## 如何使用

### 基本用法

```python
# 导入包中的函数
from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark

# 创建包含33个关键点的列表（通常来自 MediaPipe Pose）
landmarks = [Landmark(x, y, z, visibility) for _ in range(33)]

# 设置特定关键点的坐标
landmarks[23] = Landmark(0.0, 2.0, 0.0, 1.0)  # 左髋
landmarks[25] = Landmark(0.0, 1.0, 0.0, 1.0)  # 左膝
landmarks[27] = Landmark(1.0, 1.0, 0.0, 1.0)  # 左踝

# 计算左膝角度
left_knee_angle = knee_angle(landmarks, "left")
print(f"左膝角度: {left_knee_angle:.1f}°")
```

### 详细使用示例

```python
from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark, _angle_3p

# 1. 使用高级函数计算关节角度
landmarks = [Landmark(0.0, 0.0, 0.0, 1.0) for _ in range(33)]

# 设置左膝相关关键点
landmarks[23] = Landmark(0.0, 2.0, 0.0, 1.0)  # 左髋
landmarks[25] = Landmark(0.0, 1.0, 0.0, 1.0)  # 左膝
landmarks[27] = Landmark(1.0, 1.0, 0.0, 1.0)  # 左踝

# 计算左膝角度
left_knee = knee_angle(landmarks, "left")
print(f"左膝角度: {left_knee:.1f}°")

# 2. 使用低级函数直接计算三点角度
point_a = (0.0, 1.0)  # 第一点
point_b = (0.0, 0.0)  # 中心点
point_c = (1.0, 0.0)  # 第三点

angle = _angle_3p(point_a, point_b, point_c)
print(f"三点角度: {angle:.1f}°")
```

### 在Web应用中使用

```python
from flask import Flask, request, jsonify
from deeprehab_angles import knee_angle, shoulder_flexion_angle, Landmark

app = Flask(__name__)

@app.route('/calculate-angles', methods=['POST'])
def calculate_angles():
    data = request.get_json()
    landmarks_data = data['landmarks']
    
    # 转换为Landmark对象
    landmarks = [
        Landmark(lm['x'], lm['y'], lm['z'], lm['visibility'])
        for lm in landmarks_data
    ]
    
    # 计算角度
    left_knee = knee_angle(landmarks, 'left')
    right_knee = knee_angle(landmarks, 'right')
    
    return jsonify({
        'left_knee': left_knee,
        'right_knee': right_knee
    })
```

## 函数详细说明

### [_angle_3p(a, b, c)](file:///C:/Users/23849/deeprehab-pose/src/deeprehab_angles/deeprehab_angles.py#L19-L46)

计算由三个点形成的角度，其中 b 是中心点。

参数:
- `a`: 第一点 (x, y) 元组
- `b`: 中心点 (x, y) 元组
- `c`: 第三点 (x, y) 元组

返回:
- 角度值 (0-180度)

### [knee_angle(landmarks, side)](file:///C:/Users/23849/deeprehab-pose/src/deeprehab_angles/deeprehab_angles.py#L55-L80)

计算膝关节屈伸角度。

参数:
- `landmarks`: 包含33个关键点的列表
- `side`: "left" 或 "right"

返回:
- 膝关节角度值或 None（如果数据不足）

关键点索引:
- 左膝: 髋(23)-膝(25)-踝(27)
- 右膝: 髋(24)-膝(26)-踝(28)

### [shoulder_flexion_angle(landmarks, side)](file:///C:/Users/23849/deeprehab-pose/src/deeprehab_angles/deeprehab_angles.py#L83-L108)

计算肩关节屈曲角度。

参数:
- `landmarks`: 包含33个关键点的列表
- `side`: "left" 或 "right"

返回:
- 肩关节角度值或 None（如果数据不足）

关键点索引:
- 左肩: 肩(11)-肘(13)-腕(15)
- 右肩: 肩(12)-肘(14)-腕(16)

## 测试包

您可以运行包中包含的测试来验证功能：

```bash
python -m pytest src/deeprehab_angles/test_angles.py
```

## 故障排除

### "ModuleNotFoundError" 错误

如果遇到导入错误，请检查：

1. 包是否已正确安装：
   ```bash
   pip show deeprehab-angles
   ```

2. 您是否在正确的 Python 环境中：
   ```bash
   conda info
   ```

### 数据不足错误

确保您提供了完整的33个关键点数据，否则角度计算函数将返回 None。

## 更新包

如果您修改了源代码并重新构建了包，可以使用以下命令升级安装：

```bash
pip install --upgrade dist/deeprehab_angles-0.1.0-py3-none-any.whl
```