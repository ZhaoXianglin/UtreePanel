"""
主窗口类
"""

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QScrollArea, QLabel, QMessageBox,
                             QSpacerItem, QSizePolicy)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon

from widgets.custom_widgets import RoundButton, ActionCard, HeaderWidget
from ui.styles import StyleSheet


class MainWindow(QMainWindow):
    """主窗口"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Utree Panel - 机器人控制面板")
        self.setMinimumSize(500, 700)
        self.resize(600, 800)
        
        # 应用全局样式
        self.setStyleSheet(StyleSheet.get_main_style())
        
        # 初始化UI
        self.init_ui()
        
        # 居中显示
        self.center_on_screen()
    
    def init_ui(self):
        """初始化用户界面"""
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        # 滚动内容
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(20, 20, 20, 20)
        scroll_layout.setSpacing(20)
        
        # 添加顶部标题区域
        header = HeaderWidget("连接机器人", "选择要执行的动作")
        scroll_layout.addWidget(header)
        
        # 添加动作卡片
        action1 = ActionCard("动作 1", "▶")
        action1.clicked.connect(lambda: self.on_action_clicked("动作 1"))
        scroll_layout.addWidget(action1)
        
        action2 = ActionCard("动作 2", "●")
        action2.clicked.connect(lambda: self.on_action_clicked("动作 2"))
        scroll_layout.addWidget(action2)
        
        action3 = ActionCard("动作 3", "■")
        action3.clicked.connect(lambda: self.on_action_clicked("动作 3"))
        scroll_layout.addWidget(action3)
        
        # 添加分隔线
        divider = QWidget()
        divider.setFixedHeight(1)
        divider.setStyleSheet(f"background-color: {StyleSheet.COLORS['divider']};")
        scroll_layout.addWidget(divider)
        
        # 添加控制按钮区域
        control_section = self.create_control_section()
        scroll_layout.addWidget(control_section)
        
        # 添加状态区域
        status_section = self.create_status_section()
        scroll_layout.addWidget(status_section)
        
        # 添加弹性空间
        scroll_layout.addStretch()
        
        scroll.setWidget(scroll_content)
        main_layout.addWidget(scroll)
        
        # 底部工具栏
        bottom_bar = self.create_bottom_bar()
        main_layout.addWidget(bottom_bar)
    
    def create_control_section(self):
        """创建控制按钮区域"""
        section = QWidget()
        layout = QVBoxLayout(section)
        layout.setContentsMargins(0, 10, 0, 10)
        layout.setSpacing(15)
        
        # 标题
        title = QLabel("控制面板")
        title.setStyleSheet("""
            QLabel {
                color: #1A1A1A;
                font-size: 20px;
                font-weight: 600;
            }
        """)
        layout.addWidget(title)
        
        # 按钮容器
        button_container = QWidget()
        button_layout = QHBoxLayout(button_container)
        button_layout.setSpacing(15)
        
        # 连接按钮
        connect_btn = QPushButton("连接设备")
        connect_btn.setStyleSheet(StyleSheet.get_button_style('primary'))
        connect_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        connect_btn.clicked.connect(self.on_connect_clicked)
        
        # 断开按钮
        disconnect_btn = QPushButton("断开连接")
        disconnect_btn.setStyleSheet(StyleSheet.get_button_style('secondary'))
        disconnect_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        disconnect_btn.clicked.connect(self.on_disconnect_clicked)
        
        button_layout.addWidget(connect_btn)
        button_layout.addWidget(disconnect_btn)
        button_layout.addStretch()
        
        layout.addWidget(button_container)
        
        return section
    
    def create_status_section(self):
        """创建状态显示区域"""
        section = QWidget()
        layout = QVBoxLayout(section)
        layout.setContentsMargins(0, 10, 0, 0)
        layout.setSpacing(10)
        
        # 标题
        title = QLabel("设备状态")
        title.setStyleSheet("""
            QLabel {
                color: #1A1A1A;
                font-size: 20px;
                font-weight: 600;
            }
        """)
        layout.addWidget(title)
        
        # 状态卡片
        status_card = QWidget()
        status_card.setStyleSheet(f"""
            QWidget {{
                background-color: {StyleSheet.COLORS['card']};
                border-radius: 12px;
                padding: 15px;
            }}
        """)
        status_layout = QVBoxLayout(status_card)
        
        self.status_label = QLabel("● 未连接")
        self.status_label.setStyleSheet("""
            QLabel {
                color: #666666;
                font-size: 16px;
            }
        """)
        status_layout.addWidget(self.status_label)
        
        layout.addWidget(status_card)
        
        return section
    
    def create_bottom_bar(self):
        """创建底部工具栏"""
        bottom_bar = QWidget()
        bottom_bar.setStyleSheet(f"""
            QWidget {{
                background-color: {StyleSheet.COLORS['surface']};
                border-top: 1px solid {StyleSheet.COLORS['border']};
            }}
        """)
        bottom_bar.setFixedHeight(60)
        
        layout = QHBoxLayout(bottom_bar)
        layout.setContentsMargins(20, 10, 20, 10)
        
        # 左侧信息
        info_label = QLabel("Utree Panel v1.0")
        info_label.setStyleSheet(f"""
            QLabel {{
                color: {StyleSheet.COLORS['text_secondary']};
                font-size: 12px;
            }}
        """)
        
        layout.addWidget(info_label)
        layout.addStretch()
        
        # 右侧按钮
        settings_btn = QPushButton("⚙ 设置")
        settings_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {StyleSheet.COLORS['text_secondary']};
                border: none;
                padding: 5px 10px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                color: {StyleSheet.COLORS['text_primary']};
                background-color: {StyleSheet.COLORS['border']};
                border-radius: 5px;
            }}
        """)
        settings_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        settings_btn.clicked.connect(self.on_settings_clicked)
        
        layout.addWidget(settings_btn)
        
        return bottom_bar
    
    def on_action_clicked(self, action_name):
        """动作按钮点击事件"""
        QMessageBox.information(
            self,
            "动作执行",
            f"正在执行 {action_name}...",
            QMessageBox.StandardButton.Ok
        )
    
    def on_connect_clicked(self):
        """连接按钮点击事件"""
        self.status_label.setText("● 已连接")
        self.status_label.setStyleSheet("""
            QLabel {
                color: #4CAF50;
                font-size: 16px;
            }
        """)
        QMessageBox.information(
            self,
            "连接成功",
            "设备连接成功！",
            QMessageBox.StandardButton.Ok
        )
    
    def on_disconnect_clicked(self):
        """断开连接按钮点击事件"""
        self.status_label.setText("● 未连接")
        self.status_label.setStyleSheet("""
            QLabel {
                color: #666666;
                font-size: 16px;
            }
        """)
        QMessageBox.information(
            self,
            "已断开",
            "设备已断开连接。",
            QMessageBox.StandardButton.Ok
        )
    
    def on_settings_clicked(self):
        """设置按钮点击事件"""
        QMessageBox.information(
            self,
            "设置",
            "设置功能开发中...",
            QMessageBox.StandardButton.Ok
        )
    
    def center_on_screen(self):
        """将窗口居中显示在屏幕上"""
        screen = self.screen().geometry()
        window_geometry = self.frameGeometry()
        center_point = screen.center()
        window_geometry.moveCenter(center_point)
        self.move(window_geometry.topLeft())
