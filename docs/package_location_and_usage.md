# DeepRehab Pose 包位置和跨环境使用指南

## 当前包的位置

您的 `deeprehab-pose` 包当前安装在:

```
C:\Users\23849\miniconda3\envs\Deeprehab\Lib\site-packages
```

这是 Python 环境的标准包安装目录。在该目录下，您可以找到 `deeprehab_pose` 文件夹，其中包含:

- `__init__.py`: 包初始化文件
- `deeprehab_pose.py`: 主要功能实现
- `test_pose.py`: 测试文件

## 在其他环境中使用包的方法

### 方法1: 复制 wheel 文件并在新环境中安装

这是推荐的方法，适用于在任何环境中使用包。

#### 步骤:

1. **找到 wheel 文件**:
   Wheel 文件位于项目的 `dist/` 目录中:
   ```
   dist/deeprehab_pose-0.1.0-py3-none-any.whl
   ```

2. **复制 wheel 文件**:
   将 wheel 文件复制到一个方便访问的位置，例如:
   ```bash
   # 如果在 Windows 上，可以复制到本地目录
   copy dist\deeprehab_pose-0.1.0-py3-none-any.whl C:\local-packages\
   ```

3. **在目标环境中安装**:
   在您想要使用包的任何环境中运行:
   ```bash
   pip install C:\path\to\deeprehab_pose-0.1.0-py3-none-any.whl
   ```

   例如:
   ```bash
   pip install C:\local-packages\deeprehab_pose-0.1.0-py3-none-any.whl
   ```

### 方法2: 使用 pip 和本地目录

如果您想在多个环境中使用包，可以将 wheel 文件保存在一个共享位置，然后在每个环境中安装。

#### 步骤:

1. **创建一个共享目录**:
   ```bash
   mkdir C:\shared-python-packages
   ```

2. **复制包文件**:
   ```bash
   copy dist\deeprehab_pose-0.1.0-py3-none-any.whl C:\shared-python-packages\
   ```

3. **在任何环境中安装**:
   ```bash
   pip install C:\shared-python-packages\deeprehab_pose-0.1.0-py3-none-any.whl
   ```

### 方法3: 使用可编辑安装（开发用途）

如果您正在开发包并希望在修改代码时自动反映更改，可以使用可编辑安装:

```bash
# 假设您在 deeprehab-pose 项目目录中
pip install -e .
```

这将创建一个指向源代码的链接，因此对源代码的任何更改都会立即在环境中生效。

## 在不同 Python 环境中使用包

### 1. 不同的 Conda 环境

如果您有多个 Conda 环境并希望在每个环境中使用包:

```bash
# 激活目标环境
conda activate my_other_env

# 安装包
pip install C:\path\to\deeprehab_pose-0.1.0-py3-none-any.whl
```

### 2. 不同的 Python 版本

包与 Python 3.7+ 兼容，因此可以在任何支持的 Python 版本中使用:

```bash
# 使用特定 Python 版本的 pip
python3.9 -m pip install C:\path\to\deeprehab_pose-0.1.0-py3-none-any.whl
```

### 3. 虚拟环境

在虚拟环境中使用包:

```bash
# 创建虚拟环境
python -m venv my_project_env

# 激活虚拟环境 (Windows)
my_project_env\Scripts\activate

# 安装包
pip install C:\path\to\deeprehab_pose-0.1.0-py3-none-any.whl
```

## 验证包在新环境中的安装

创建一个简单的测试脚本来验证包是否在新环境中正确安装:

```python
# test_package_in_new_env.py
try:
    # 导入包组件
    from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError
    print("✅ 成功导入 deeprehab_pose 包的所有组件")
    
    # 测试创建 Landmark 对象
    landmark = Landmark(x=0.1, y=0.2, z=0.3, visibility=0.95)
    print(f"✅ 成功创建 Landmark 对象: {landmark}")
    
    # 测试函数是否存在
    print(f"✅ extract_landmarks 函数: {extract_landmarks}")
    print(f"✅ InvalidVideoError 类: {InvalidVideoError}")
    
    print("\n🎉 包在当前环境中正确安装并可正常使用!")
    
except ImportError as e:
    print(f"❌ 导入错误: {e}")
    print("请确保包已正确安装")
except Exception as e:
    print(f"❌ 其他错误: {e}")
```

## 更新包

如果您更新了包并重新构建了 wheel 文件，可以使用以下命令升级安装:

```bash
pip install --upgrade C:\path\to\new\deeprehab_pose-0.1.0-py3-none-any.whl
```

## 故障排除

### "ModuleNotFoundError" 错误

如果遇到 `ModuleNotFoundError: No module named 'deeprehab_pose'` 错误:

1. **检查环境**:
   ```bash
   conda info  # 检查当前环境
   pip list    # 查看已安装的包
   ```

2. **重新安装包**:
   ```bash
   pip install --force-reinstall C:\path\to\deeprehab_pose-0.1.0-py3-none-any.whl
   ```

### 路径问题

确保 wheel 文件路径正确且可访问:

```bash
# 检查文件是否存在
dir C:\path\to\deeprehab_pose-0.1.0-py3-none-any.whl
```

## 最佳实践

1. **保留多个版本**: 保存不同版本的 wheel 文件以便回滚
2. **文档记录**: 记录在哪些环境中安装了包
3. **版本控制**: 在项目中明确指定使用的包版本
4. **备份**: 定期备份重要的 wheel 文件

通过这些方法，您可以在任何 Python 环境中轻松使用 `deeprehab-pose` 包。