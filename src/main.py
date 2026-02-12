"""
UtreePanel - 主入口文件
"""

import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from ui.main_window import MainWindow
from utils.config import Config


def main():
    """主函数"""
    # 启用高DPI支持
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    # 创建应用程序
    app = QApplication(sys.argv)
    app.setApplicationName("Utree Panel")
    app.setOrganizationName("Utree")
    
    # 设置应用程序样式
    app.setStyle('Fusion')
    
    # 加载配置
    config = Config()
    
    # 创建并显示主窗口
    window = MainWindow()
    window.show()
    
    # 运行应用程序
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
