"""
配置管理
"""

import json
import os
from pathlib import Path


class Config:
    """应用程序配置管理"""
    
    def __init__(self):
        self.config_dir = Path.home() / '.utree_panel'
        self.config_file = self.config_dir / 'config.json'
        self.config = self.load_config()
    
    def load_config(self):
        """加载配置"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"加载配置失败: {e}")
                return self.get_default_config()
        return self.get_default_config()
    
    def save_config(self):
        """保存配置"""
        try:
            self.config_dir.mkdir(parents=True, exist_ok=True)
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"保存配置失败: {e}")
    
    @staticmethod
    def get_default_config():
        """获取默认配置"""
        return {
            'window': {
                'width': 600,
                'height': 800,
                'x': None,
                'y': None
            },
            'robot': {
                'host': 'localhost',
                'port': 8080,
                'timeout': 5000
            },
            'ui': {
                'theme': 'light',
                'language': 'zh_CN'
            }
        }
    
    def get(self, key, default=None):
        """获取配置值"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
    
    def set(self, key, value):
        """设置配置值"""
        keys = key.split('.')
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self.save_config()
