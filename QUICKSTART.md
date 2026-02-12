# 快速开始指南

## 1. 环境准备

确保你的系统已安装：
- Python 3.8 或更高版本
- pip 包管理器

检查 Python 版本：
```bash
python3 --version
```

## 2. 安装依赖

### 方法一：使用虚拟环境（推荐）

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 方法二：直接安装

```bash
pip install -r requirements.txt
```

## 3. 运行应用

### 方法一：使用运行脚本

```bash
# macOS/Linux
./run.sh

# Windows
run.bat
```

### 方法二：直接运行 Python

```bash
cd src
python3 main.py
```

### 方法三：作为模块运行

```bash
python3 -m src.main
```

## 4. 界面说明

### 主要区域

1. **顶部标题区**: 显示"连接机器人"标题和副标题
2. **动作区**: 显示多个动作卡片，点击执行对应动作
3. **控制面板**: 包含连接和断开按钮
4. **状态区域**: 显示当前设备连接状态
5. **底部工具栏**: 显示版本信息和设置按钮

### 基本操作

- **执行动作**: 点击动作卡片或右侧圆形按钮
- **连接设备**: 点击"连接设备"按钮
- **断开连接**: 点击"断开连接"按钮
- **打开设置**: 点击底部工具栏的"⚙ 设置"按钮

## 5. 常见问题

### Q: 提示缺少 PyQt6 模块？
A: 运行 `pip install PyQt6` 安装依赖

### Q: 窗口显示异常？
A: 确保系统支持 Qt6，并更新显卡驱动

### Q: 如何修改配置？
A: 编辑 `~/.utree_panel/config.json` 文件

## 6. 下一步

- 阅读 [README.md](README.md) 了解更多功能
- 查看 [CHANGELOG.md](CHANGELOG.md) 了解版本更新
- 修改代码自定义你的面板

---

有问题？欢迎提交 Issue！
