# 打包成 EXE 文件说明

## 快速开始（推荐新手）

### 方法一：使用简单打包脚本（最简单）

1. **双击运行** `build_simple.bat`
2. 等待打包完成（约2-5分钟）
3. 在 `dist` 文件夹找到 `NonASCIIDetector.exe`

就这么简单！

### 方法二：使用完整打包脚本

```cmd
# 打包两个版本（CLI + 交互式）
build.bat

# 只打包命令行版本
build.bat cli

# 只打包交互式版本
build.bat interactive

# 清理构建文件
build.bat clean
```

## 详细步骤

### 1. 安装 PyInstaller

```cmd
pip install pyinstaller
```

### 2. 选择打包方式

#### 方式A：使用配置文件（推荐）

```cmd
# 打包交互式版本（用户友好）
pyinstaller build_interactive.spec

# 打包命令行版本（支持参数）
pyinstaller build_cli.spec
```

#### 方式B：使用命令行

```cmd
# 单文件打包
pyinstaller --onefile --name="NonASCIIDetector" ui/cli_interface.py

# 带配置文件的打包
pyinstaller --onefile ^
    --name="NonASCIIDetector" ^
    --add-data="config.yaml;." ^
    --hidden-import=pandas ^
    --hidden-import=openpyxl ^
    --hidden-import=pyreadstat ^
    ui/cli_interface.py
```

### 3. 查找生成的文件

打包完成后，在 `dist` 文件夹中找到：
- `NonASCIIDetector-Interactive.exe` - 交互式版本
- `NonASCIIDetector-CLI.exe` - 命令行版本

## 使用打包后的程序

### 交互式版本（推荐普通用户）

1. **双击** `NonASCIIDetector-Interactive.exe`
2. 按提示输入：
   - 要扫描的目录路径
   - 输出目录（可选）
   - 文件类型选择
3. 确认后开始检测
4. 完成后查看生成的 Excel 报告

### 命令行版本（适合高级用户）

```cmd
# 基本使用
NonASCIIDetector-CLI.exe "C:\path\to\esub\package"

# 指定输出目录
NonASCIIDetector-CLI.exe "C:\path\to\esub\package" --output "C:\output"

# 使用配置文件
NonASCIIDetector-CLI.exe "C:\path\to\esub\package" --config config.yaml

# 调试模式
NonASCIIDetector-CLI.exe "C:\path\to\esub\package" --log-level DEBUG
```

## 文件大小说明

打包后的 EXE 文件大小约为：
- **单文件版本**：50-80 MB
- **文件夹版本**：100-150 MB（但启动更快）

这是正常的，因为包含了：
- Python 解释器
- pandas、openpyxl、pyreadstat 等库
- 所有依赖项

## 分发建议

### 给其他人使用

1. **简单分发**：只发送 `.exe` 文件
   - 优点：简单
   - 缺点：文件较大，首次启动慢

2. **完整分发**：发送整个 `dist` 文件夹
   - 优点：启动快，包含文档
   - 缺点：文件多

3. **专业分发**：创建安装包
   - 使用 Inno Setup 创建安装程序
   - 提供卸载功能
   - 更专业

### 创建便携版

将以下文件打包到一个文件夹：
```
NonASCIIDetector_Portable/
├── NonASCIIDetector.exe
├── config.yaml
├── README.txt
└── 使用说明.txt
```

压缩成 ZIP 文件分发。

## 常见问题

### Q1: 打包失败，提示找不到模块

**解决方案**：
```cmd
# 安装所有依赖
pip install -r requirements.txt

# 重新打包
build.bat
```

### Q2: 打包的文件太大

**解决方案**：
```cmd
# 使用虚拟环境，只安装必需的包
python -m venv venv_build
venv_build\Scripts\activate
pip install pandas openpyxl pyreadstat PyYAML pyinstaller
pyinstaller build_interactive.spec
```

### Q3: 杀毒软件报警

**原因**：PyInstaller 打包的程序可能被误报

**解决方案**：
1. 添加到杀毒软件白名单
2. 使用 Nuitka 代替 PyInstaller
3. 对 EXE 进行数字签名

### Q4: 运行时找不到配置文件

**解决方案**：
- 确保 `config.yaml` 在 EXE 同一目录
- 或使用 `--add-data` 将配置文件打包进去

### Q5: 在其他电脑上无法运行

**检查**：
1. 是否是 64 位 Windows 系统
2. 是否安装了 Visual C++ Redistributable
3. 查看日志文件 `non_ascii_detector.log`

## 高级选项

### 添加图标

1. 准备 `.ico` 文件（推荐 256x256）
2. 修改 spec 文件：
   ```python
   icon='icon.ico'
   ```
3. 重新打包

### 隐藏控制台窗口（GUI程序）

修改 spec 文件：
```python
console=False  # 改为 False
```

### 添加版本信息

创建 `version_info.txt` 并在打包时使用：
```cmd
pyinstaller --version-file=version_info.txt build_interactive.spec
```

### 优化启动速度

使用文件夹模式而非单文件：
```cmd
pyinstaller --onedir build_interactive.spec
```

## 测试打包结果

### 在干净环境测试

1. 使用没有安装 Python 的电脑
2. 或使用虚拟机
3. 确保程序可以独立运行

### 测试清单

- [ ] 程序可以启动
- [ ] 可以选择目录
- [ ] 可以扫描文件
- [ ] 可以生成 Excel 报告
- [ ] 日志文件正常生成
- [ ] 所有功能正常工作

## 性能对比

| 打包方式 | 文件大小 | 启动速度 | 分发难度 |
|---------|---------|---------|---------|
| 单文件 | 50-80MB | 慢（3-5秒） | 简单 |
| 文件夹 | 100-150MB | 快（<1秒） | 中等 |
| Nuitka | 30-50MB | 最快 | 简单 |

## 推荐配置

### 日常使用
```cmd
build.bat interactive
```
生成：`NonASCIIDetector-Interactive.exe`

### 批处理/自动化
```cmd
build.bat cli
```
生成：`NonASCIIDetector-CLI.exe`

### 完整版（推荐分发）
```cmd
build.bat
```
生成两个版本，满足不同需求

## 更多信息

详细的打包指南请查看：[`PACKAGING_GUIDE.md`](PACKAGING_GUIDE.md)

## 技术支持

如遇问题：
1. 查看 `non_ascii_detector.log` 日志文件
2. 查看 PyInstaller 文档
3. 检查是否所有依赖都已安装

---

**祝打包顺利！**
