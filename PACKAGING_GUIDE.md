# Windows EXE 打包指南

## 概述

本指南介绍如何将 `non_ascii_detector` 打包成独立的 Windows 可执行文件（.exe），使其可以在没有安装 Python 的 Windows 系统上运行。

## 方法一：使用 PyInstaller（推荐）

### 1. 安装 PyInstaller

```bash
pip install pyinstaller
```

### 2. 基本打包命令

#### 打包命令行版本（main.py）

```bash
# 单文件模式（所有内容打包到一个exe）
pyinstaller --onefile --name="NonASCIIDetector" main.py

# 单目录模式（exe + 依赖文件夹，启动更快）
pyinstaller --onedir --name="NonASCIIDetector" main.py
```

#### 打包交互式CLI版本（推荐）

```bash
# 单文件模式
pyinstaller --onefile --name="NonASCIIDetector-CLI" ui/cli_interface.py

# 单目录模式
pyinstaller --onedir --name="NonASCIIDetector-CLI" ui/cli_interface.py
```

### 3. 使用配置文件打包（推荐）

我们提供了预配置的 `.spec` 文件，使用以下命令：

```bash
# 打包命令行版本
pyinstaller build_cli.spec

# 打包交互式版本
pyinstaller build_interactive.spec

# 打包两个版本
pyinstaller build_cli.spec
pyinstaller build_interactive.spec
```

### 4. 高级打包选项

```bash
pyinstaller --onefile \
    --name="NonASCIIDetector" \
    --icon="icon.ico" \
    --add-data="config.yaml;." \
    --hidden-import=pandas \
    --hidden-import=openpyxl \
    --hidden-import=pyreadstat \
    --hidden-import=yaml \
    --console \
    main.py
```

参数说明：
- `--onefile`: 打包成单个exe文件
- `--onedir`: 打包成文件夹（包含exe和依赖）
- `--name`: 指定exe文件名
- `--icon`: 指定图标文件（可选）
- `--add-data`: 添加数据文件（格式：源路径;目标路径）
- `--hidden-import`: 显式导入可能被遗漏的模块
- `--console`: 显示控制台窗口
- `--noconsole`: 隐藏控制台窗口（GUI程序使用）

## 方法二：使用 cx_Freeze

### 1. 安装 cx_Freeze

```bash
pip install cx_Freeze
```

### 2. 使用提供的 setup_freeze.py

```bash
python setup_freeze.py build
```

生成的exe文件在 `build/exe.win-amd64-3.x/` 目录下。

## 方法三：使用 Nuitka（最快性能）

### 1. 安装 Nuitka

```bash
pip install nuitka
```

### 2. 打包命令

```bash
# 基本打包
nuitka --standalone --onefile main.py

# 带优化的打包
nuitka --standalone --onefile --enable-plugin=numpy --enable-plugin=pandas main.py
```

## 打包后的文件结构

### 单文件模式（--onefile）

```
dist/
└── NonASCIIDetector.exe    # 独立可执行文件
```

### 单目录模式（--onedir）

```
dist/
└── NonASCIIDetector/
    ├── NonASCIIDetector.exe    # 主程序
    ├── config.yaml              # 配置文件
    ├── _internal/               # 依赖库文件夹
    │   ├── pandas/
    │   ├── openpyxl/
    │   ├── pyreadstat/
    │   └── ...
    └── README.txt               # 使用说明
```

## 使用打包后的程序

### 命令行版本

```cmd
# 基本使用
NonASCIIDetector.exe "C:\path\to\esub\package"

# 指定输出目录
NonASCIIDetector.exe "C:\path\to\esub\package" --output "C:\output"

# 使用配置文件
NonASCIIDetector.exe "C:\path\to\esub\package" --config config.yaml
```

### 交互式版本

直接双击 `NonASCIIDetector-CLI.exe` 运行，然后按提示操作。

## 分发建议

### 方案一：单文件分发（简单）

优点：
- 只需分发一个exe文件
- 用户使用简单

缺点：
- 文件较大（50-100MB）
- 首次启动较慢（需要解压）

适用场景：
- 临时使用
- 不频繁运行

### 方案二：单目录分发（推荐）

优点：
- 启动速度快
- 可以包含配置文件和文档
- 更新方便

缺点：
- 需要分发整个文件夹
- 文件较多

适用场景：
- 长期使用
- 频繁运行
- 需要自定义配置

### 创建安装包

使用 Inno Setup 创建专业的安装程序：

1. 下载并安装 [Inno Setup](https://jrsoftware.org/isinfo.php)
2. 使用提供的 `installer.iss` 脚本
3. 编译生成 `NonASCIIDetector_Setup.exe`

## 常见问题

### 1. 打包后运行报错：找不到模块

**解决方案**：使用 `--hidden-import` 显式导入

```bash
pyinstaller --onefile --hidden-import=pandas --hidden-import=openpyxl main.py
```

### 2. 打包后文件过大

**解决方案**：
- 使用虚拟环境，只安装必需的包
- 使用 `--exclude-module` 排除不需要的模块
- 使用 UPX 压缩（PyInstaller 自动支持）

```bash
# 创建干净的虚拟环境
python -m venv venv_build
venv_build\Scripts\activate
pip install -r requirements.txt
pip install pyinstaller
pyinstaller build_cli.spec
```

### 3. 配置文件找不到

**解决方案**：使用 `--add-data` 包含配置文件

```bash
pyinstaller --onefile --add-data="config.yaml;." main.py
```

在代码中使用相对路径：

```python
import sys
import os

if getattr(sys, 'frozen', False):
    # 打包后的路径
    base_path = sys._MEIPASS
else:
    # 开发环境路径
    base_path = os.path.dirname(__file__)

config_path = os.path.join(base_path, 'config.yaml')
```

### 4. 杀毒软件误报

**解决方案**：
- 使用代码签名证书签名exe文件
- 向杀毒软件厂商报告误报
- 使用 Nuitka 代替 PyInstaller（误报率更低）

### 5. 打包后运行速度慢

**解决方案**：
- 使用 `--onedir` 代替 `--onefile`
- 使用 Nuitka 编译（性能最好）
- 优化代码，减少启动时的导入

## 测试打包结果

### 1. 在干净的Windows系统测试

- 使用虚拟机或没有安装Python的电脑
- 确保程序可以独立运行

### 2. 测试所有功能

```cmd
# 测试基本功能
NonASCIIDetector.exe "test_data"

# 测试参数
NonASCIIDetector.exe "test_data" --output "output" --log-level DEBUG

# 测试配置文件
NonASCIIDetector.exe "test_data" --config config.yaml
```

### 3. 检查输出

- 验证Excel文件生成正确
- 检查日志文件
- 确认所有功能正常

## 快速开始

### 最简单的打包方法

```bash
# 1. 安装 PyInstaller
pip install pyinstaller

# 2. 进入项目目录
cd non_ascii_detector

# 3. 打包交互式版本（推荐新手使用）
pyinstaller --onefile --name="NonASCIIDetector" ui/cli_interface.py

# 4. 找到生成的exe
# 位置：dist/NonASCIIDetector.exe
```

### 使用打包好的程序

```cmd
# 双击运行，按提示操作
NonASCIIDetector.exe
```

## 自动化打包脚本

我们提供了自动化打包脚本 `build.bat`（Windows）：

```cmd
# 运行打包脚本
build.bat

# 生成的文件在 dist/ 目录
```

## 推荐配置

### 日常使用（推荐）

```bash
pyinstaller build_interactive.spec
```

生成：`dist/NonASCIIDetector-Interactive.exe`

特点：
- 交互式界面，用户友好
- 单文件，易于分发
- 包含配置文件

### 批处理/自动化

```bash
pyinstaller build_cli.spec
```

生成：`dist/NonASCIIDetector-CLI.exe`

特点：
- 命令行界面
- 支持参数
- 适合脚本调用

### 完整版（包含文档）

```bash
pyinstaller build_full.spec
```

生成：`dist/NonASCIIDetector/`（文件夹）

特点：
- 包含所有文档
- 包含配置文件
- 启动速度快
- 适合长期使用

## 版本信息

在打包时添加版本信息（Windows）：

创建 `version_info.txt`：

```
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1, 0, 0, 0),
    prodvers=(1, 0, 0, 0),
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
  ),
  kids=[
    StringFileInfo(
      [
      StringTable(
        u'040904B0',
        [StringStruct(u'CompanyName', u'Your Company'),
        StringStruct(u'FileDescription', u'Non-ASCII Character Detector'),
        StringStruct(u'FileVersion', u'1.0.0.0'),
        StringStruct(u'InternalName', u'NonASCIIDetector'),
        StringStruct(u'LegalCopyright', u'Copyright (c) 2024'),
        StringStruct(u'OriginalFilename', u'NonASCIIDetector.exe'),
        StringStruct(u'ProductName', u'Non-ASCII Character Detector'),
        StringStruct(u'ProductVersion', u'1.0.0.0')])
      ]
    ),
    VarFileInfo([VarStruct(u'Translation', [1033, 1200])])
  ]
)
```

使用：

```bash
pyinstaller --onefile --version-file=version_info.txt main.py
```

## 总结

推荐使用 **PyInstaller + build_interactive.spec** 进行打包，这是最简单且效果最好的方案。

如需帮助，请查看：
- [PyInstaller 官方文档](https://pyinstaller.org/)
- [常见问题解答](https://pyinstaller.readthedocs.io/en/stable/when-things-go-wrong.html)
