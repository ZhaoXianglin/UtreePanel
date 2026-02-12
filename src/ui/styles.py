"""
全局样式表定义
"""


class StyleSheet:
    """应用程序样式表"""
    
    # 现代化配色方案
    COLORS = {
        'primary': '#4A90E2',
        'primary_hover': '#357ABD',
        'primary_pressed': '#2868A8',
        'background': '#FFFFFF',
        'surface': '#F8F9FA',
        'card': '#F5F5F5',
        'text_primary': '#1A1A1A',
        'text_secondary': '#666666',
        'text_disabled': '#AAAAAA',
        'border': '#E0E0E0',
        'divider': '#EEEEEE',
    }
    
    @staticmethod
    def get_main_style():
        """获取主窗口样式"""
        return f"""
            QMainWindow {{
                background-color: {StyleSheet.COLORS['background']};
            }}
            
            QWidget {{
                font-family: 'PingFang SC', 'Segoe UI', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
            }}
            
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
            
            QScrollBar:vertical {{
                border: none;
                background: {StyleSheet.COLORS['surface']};
                width: 10px;
                border-radius: 5px;
                margin: 0px;
            }}
            
            QScrollBar::handle:vertical {{
                background: {StyleSheet.COLORS['border']};
                border-radius: 5px;
                min-height: 30px;
            }}
            
            QScrollBar::handle:vertical:hover {{
                background: {StyleSheet.COLORS['text_disabled']};
            }}
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                border: none;
                background: none;
                height: 0px;
            }}
            
            QScrollBar:horizontal {{
                border: none;
                background: {StyleSheet.COLORS['surface']};
                height: 10px;
                border-radius: 5px;
                margin: 0px;
            }}
            
            QScrollBar::handle:horizontal {{
                background: {StyleSheet.COLORS['border']};
                border-radius: 5px;
                min-width: 30px;
            }}
            
            QScrollBar::handle:horizontal:hover {{
                background: {StyleSheet.COLORS['text_disabled']};
            }}
            
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
                border: none;
                background: none;
                width: 0px;
            }}
            
            QPushButton {{
                background-color: {StyleSheet.COLORS['primary']};
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: 500;
            }}
            
            QPushButton:hover {{
                background-color: {StyleSheet.COLORS['primary_hover']};
            }}
            
            QPushButton:pressed {{
                background-color: {StyleSheet.COLORS['primary_pressed']};
            }}
            
            QPushButton:disabled {{
                background-color: {StyleSheet.COLORS['border']};
                color: {StyleSheet.COLORS['text_disabled']};
            }}
        """
    
    @staticmethod
    def get_button_style(variant='primary'):
        """获取按钮样式"""
        if variant == 'primary':
            return f"""
                QPushButton {{
                    background-color: {StyleSheet.COLORS['primary']};
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 12px 24px;
                    font-size: 15px;
                    font-weight: 500;
                    min-width: 120px;
                }}
                QPushButton:hover {{
                    background-color: {StyleSheet.COLORS['primary_hover']};
                }}
                QPushButton:pressed {{
                    background-color: {StyleSheet.COLORS['primary_pressed']};
                }}
            """
        elif variant == 'secondary':
            return f"""
                QPushButton {{
                    background-color: {StyleSheet.COLORS['card']};
                    color: {StyleSheet.COLORS['text_primary']};
                    border: 1px solid {StyleSheet.COLORS['border']};
                    border-radius: 8px;
                    padding: 12px 24px;
                    font-size: 15px;
                    font-weight: 500;
                    min-width: 120px;
                }}
                QPushButton:hover {{
                    background-color: {StyleSheet.COLORS['border']};
                }}
                QPushButton:pressed {{
                    background-color: #D0D0D0;
                }}
            """
        return ""
