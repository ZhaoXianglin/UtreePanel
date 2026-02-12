# Utree Panel - 机器人控制面板

一个使用 PyQt6 构建的现代化机器人控制面板应用程序。

## ✨ 特性

- 🎨 现代化 UI 设计，采用扁平化风格
- 🔄 响应式布局，自适应不同屏幕尺寸
- 🎯 直观的操作界面
- ⚙️ 可配置的设置选项
- 📱 跨平台支持（Windows、macOS、Linux）

## 🚀 快速开始

### 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 安装步骤

1. **克隆或下载项目**

```bash
cd UtreePanel
```

2. **创建虚拟环境（推荐）**

```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

3. **安装依赖**

```bash
pip install -r requirements.txt
```

### 运行应用

```bash
cd src
python main.py
```

或者从项目根目录运行：

```bash
python -m src.main
```

## 📁 项目结构

```
UtreePanel/
├── src/                    # 源代码目录
│   ├── __init__.py
│   ├── main.py            # 主入口文件
│   ├── ui/                # 用户界面模块
│   │   ├── __init__.py
│   │   ├── main_window.py # 主窗口
│   │   └── styles.py      # 样式定义
│   ├── widgets/           # 自定义组件
│   │   ├── __init__.py
│   │   └── custom_widgets.py
│   └── utils/             # 工具模块
│       ├── __init__.py
│       └── config.py      # 配置管理
├── resources/             # 资源文件
│   ├── icons/            # 图标资源
│   └── styles/           # 样式表
├── requirements.txt       # 依赖列表
└── README.md             # 项目说明
```

## 🎯 功能说明

### 主要功能

- **连接机器人**: 通过界面连接到机器人设备
- **动作控制**: 执行预定义的机器人动作
- **状态监控**: 实时显示设备连接状态
- **设置管理**: 配置应用程序参数

### 界面组件

- **HeaderWidget**: 页面标题组件
- **ActionCard**: 动作卡片，用于展示和触发动作
- **RoundButton**: 圆形按钮组件
- **状态显示**: 实时显示连接状态

## 🛠️ 开发指南

### 添加新动作

在 `src/ui/main_window.py` 中的 `init_ui` 方法里添加新的动作卡片：

```python
action_new = ActionCard("新动作", "◆")
action_new.clicked.connect(lambda: self.on_action_clicked("新动作"))
scroll_layout.addWidget(action_new)
```

### 自定义样式

修改 `src/ui/styles.py` 中的 `COLORS` 字典来改变配色方案：

```python
COLORS = {
    'primary': '#4A90E2',  # 主色调
    'background': '#FFFFFF',  # 背景色
    # ... 更多颜色
}
```

### 配置管理

应用配置保存在用户目录下的 `.utree_panel/config.json`：

- macOS/Linux: `~/.utree_panel/config.json`
- Windows: `C:\Users\<用户名>\.utree_panel\config.json`

## 📝 待办事项

- [ ] 实现真实的机器人连接功能
- [ ] 添加更多动作类型
- [ ] 支持自定义动作
- [ ] 添加日志记录功能
- [ ] 实现数据可视化
- [ ] 支持多语言

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 👨‍💻 作者

Your Name

## 🙏 致谢

感谢 Qt 和 PyQt6 团队提供优秀的 GUI 框架。

---

**注意**: 这是一个示例项目，实际的机器人连接功能需要根据具体的机器人 API 实现。
