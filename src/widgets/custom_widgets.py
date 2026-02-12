"""
自定义Qt组件
"""

from PyQt6.QtWidgets import QPushButton, QWidget, QLabel, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt, QSize, pyqtSignal, QPropertyAnimation, QEasingCurve, QRect
from PyQt6.QtGui import QPainter, QColor, QPen, QFont


class RoundButton(QPushButton):
    """圆形按钮组件"""
    
    def __init__(self, icon_text="", size=80, parent=None):
        super().__init__(parent)
        self.icon_text = icon_text
        self.button_size = size
        self.is_hovered = False
        
        self.setFixedSize(size, size)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # 设置样式
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: #E0E0E0;
                border: none;
                border-radius: {size // 2}px;
                color: #666666;
                font-size: 24px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #C8C8C8;
            }}
            QPushButton:pressed {{
                background-color: #B0B0B0;
            }}
        """)
        
        if icon_text:
            self.setText(icon_text)
    
    def enterEvent(self, event):
        """鼠标进入事件"""
        self.is_hovered = True
        super().enterEvent(event)
    
    def leaveEvent(self, event):
        """鼠标离开事件"""
        self.is_hovered = False
        super().leaveEvent(event)


class ActionCard(QWidget):
    """动作卡片组件"""
    
    clicked = pyqtSignal()
    
    def __init__(self, title="动作", icon_text="", parent=None):
        super().__init__(parent)
        self.title = title
        self.is_hovered = False
        
        self.setup_ui(icon_text)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
    
    def setup_ui(self, icon_text):
        """设置UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 15, 20, 15)
        layout.setSpacing(15)
        
        # 标题标签
        title_label = QLabel(self.title)
        title_label.setStyleSheet("""
            QLabel {
                color: #333333;
                font-size: 18px;
                font-weight: 500;
                background: transparent;
            }
        """)
        
        # 圆形图标按钮
        self.icon_button = RoundButton(icon_text, size=60)
        
        layout.addWidget(title_label)
        layout.addStretch()
        layout.addWidget(self.icon_button)
        
        # 设置卡片样式
        self.setStyleSheet("""
            ActionCard {
                background-color: #F5F5F5;
                border-radius: 12px;
            }
            ActionCard:hover {
                background-color: #EBEBEB;
            }
        """)
        
        self.setMinimumHeight(90)
    
    def mousePressEvent(self, event):
        """鼠标点击事件"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(event)
    
    def enterEvent(self, event):
        """鼠标进入事件"""
        self.is_hovered = True
        self.update()
        super().enterEvent(event)
    
    def leaveEvent(self, event):
        """鼠标离开事件"""
        self.is_hovered = False
        self.update()
        super().leaveEvent(event)


class HeaderWidget(QWidget):
    """标题组件"""
    
    def __init__(self, title="标题", subtitle="", parent=None):
        super().__init__(parent)
        self.setup_ui(title, subtitle)
    
    def setup_ui(self, title, subtitle):
        """设置UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 10)
        layout.setSpacing(5)
        
        # 主标题
        title_label = QLabel(title)
        title_label.setStyleSheet("""
            QLabel {
                color: #1A1A1A;
                font-size: 28px;
                font-weight: 600;
                background: transparent;
            }
        """)
        
        layout.addWidget(title_label)
        
        # 副标题（如果有）
        if subtitle:
            subtitle_label = QLabel(subtitle)
            subtitle_label.setStyleSheet("""
                QLabel {
                    color: #666666;
                    font-size: 14px;
                    background: transparent;
                }
            """)
            layout.addWidget(subtitle_label)
        
        self.setStyleSheet("""
            HeaderWidget {
                background: transparent;
            }
        """)
