# 打包问题修复说明

## 问题描述

打包后运行 EXE 文件时出现错误：
```
ModuleNotFoundError: No module named 'config'
```

## 原因分析

原代码使用了相对导入（如 `from config import Config`），这在开发环境中可以正常工作，但在 PyInstaller 打包后会找不到模块。

## 已修复的文件

### 1. [`main.py`](main.py)
- ✅ 修改导入语句为绝对导入
- ✅ 添加 PyInstaller 运行时路径检测
- ✅ 使用 `sys._MEIPASS` 处理打包后的路径

**修改内容**：
```python
# 修改前
from config import Config
from core.file_scanner import FileScanner
from detectors import XPTDetector, TextDetector
from exporters import ExcelExporter

# 修改后
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    application_path = sys._MEIPASS
else:
    # Running as script
    application_path = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, application_path)

from config.config import Config
from core.file_scanner import FileScanner
from detectors.xpt_detector import XPTDetector
from detectors.text_detector import TextDetector
from exporters.excel_exporter import ExcelExporter
```

### 2. [`ui/cli_interface.py`](ui/cli_interface.py)
- ✅ 修改导入语句为绝对导入
- ✅ 添加 PyInstaller 运行时路径检测

**修改内容**：
```python
# 修改前
from config import Config
from main import NonASCIIDetector

# 修改后
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    application_path = sys._MEIPASS
else:
    # Running as script
    application_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

sys.path.insert(0, application_path)

from config.config import Config
from main import NonASCIIDetector
```

### 3. [`build_cli.spec`](build_cli.spec)
- ✅ 添加所有项目模块到 `hiddenimports`
- ✅ 确保 PyInstaller 能找到所有依赖

**添加的隐藏导入**：
```python
hiddenimports = [
    # ... 原有的导入 ...
    # Project modules
    'config',
    'config.config',
    'core',
    'core.char_detector',
    'core.file_scanner',
    'detectors',
    'detectors.base_detector',
    'detectors.xpt_detector',
    'detectors.text_detector',
    'exporters',
    'exporters.excel_exporter',
    'utils',
    'utils.char_utils',
    'utils.file_utils',
]
```

### 4. [`build_interactive.spec`](build_interactive.spec)
- ✅ 同样添加所有项目模块到 `hiddenimports`
- ✅ 额外添加 `main` 模块

### 5. [`build_simple.bat`](build_simple.bat)
- ✅ 在命令行参数中添加所有项目模块的 `--hidden-import`

## 现在如何打包

### 方法一：使用修复后的简单脚本（推荐）

```cmd
cd non_ascii_detector
build_simple.bat
```

### 方法二：使用完整脚本

```cmd
cd non_ascii_detector

# 打包两个版本
build.bat

# 或只打包交互式版本
build.bat interactive

# 或只打包命令行版本
build.bat cli
```

### 方法三：手动使用 PyInstaller

```cmd
cd non_ascii_detector

# 使用修复后的 spec 文件
pyinstaller build_interactive.spec

# 或
pyinstaller build_cli.spec
```

## 验证修复

打包完成后，测试 EXE 文件：

```cmd
# 进入 dist 目录
cd dist

# 测试运行（应该不再报错）
NonASCIIDetector.exe

# 或测试命令行版本
NonASCIIDetector-CLI.exe --help
```

## 预期结果

✅ 程序正常启动
✅ 显示欢迎界面
✅ 可以输入目录路径
✅ 可以正常扫描文件
✅ 可以生成 Excel 报告

## 如果仍有问题

### 1. 清理并重新打包

```cmd
# 清理旧文件
build.bat clean

# 重新打包
build_simple.bat
```

### 2. 检查依赖是否完整

```cmd
# 确保所有依赖已安装
pip install -r requirements.txt
pip install pyinstaller
```

### 3. 使用调试模式

修改 spec 文件，启用调试：
```python
exe = EXE(
    # ...
    debug=True,  # 改为 True
    # ...
)
```

然后重新打包，查看详细错误信息。

### 4. 检查日志文件

运行 EXE 后，查看生成的日志文件：
- `non_ascii_detector.log`

## 技术说明

### PyInstaller 打包原理

PyInstaller 将 Python 程序打包成独立可执行文件时：
1. 将所有代码和依赖打包到一个临时目录
2. 运行时解压到 `sys._MEIPASS` 目录
3. 从该目录加载模块

### 为什么需要修改导入

- **开发环境**：使用相对导入（`from config import Config`）可以工作
- **打包后**：需要使用绝对导入（`from config.config import Config`）
- **原因**：PyInstaller 改变了模块的查找路径

### sys._MEIPASS 的作用

```python
if getattr(sys, 'frozen', False):
    # 打包后运行：使用 PyInstaller 的临时目录
    application_path = sys._MEIPASS
else:
    # 开发环境：使用脚本所在目录
    application_path = os.path.dirname(os.path.abspath(__file__))
```

这样可以确保代码在开发和打包后都能正常工作。

## 总结

所有导入问题已修复，现在可以正常打包和运行了！

**推荐打包命令**：
```cmd
build_simple.bat
```

**生成文件**：
```
dist/NonASCIIDetector.exe
```

**使用方法**：
双击运行，按提示操作即可。
