# -*- coding: utf-8 -*-
"""
ComfyUI 随机文本插件
包含：带索引文本处理器、简单动态文本 V1、简单动态文本、简单动态文本连结
"""

import os
import sys

# 获取当前目录
current_dir = os.path.dirname(os.path.abspath(__file__))

# 导入模块
try:
    import importlib.util
    spec = importlib.util.spec_from_file_location("RandomText", os.path.join(current_dir, "RandomText.py"))
    RandomText_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(RandomText_module)
    
    TextWithIndex = RandomText_module.TextWithIndex
    SimpleDynamicTextV1 = RandomText_module.SimpleDynamicTextV1
    SimpleDynamicText = RandomText_module.SimpleDynamicText
    SimpleDynamicTextConcat = RandomText_module.SimpleDynamicTextConcat
    
except Exception as e:
    print(f"[RandomText] 加载失败: {e}")
    import traceback
    traceback.print_exc()
    
    # 如果失败，创建空节点
    class DummyNode:
        @classmethod
        def INPUT_TYPES(cls):
            return {"required": {}}
        RETURN_TYPES = ()
        FUNCTION = "dummy"
        CATEGORY = "📁 动态文本工具"
        def dummy(self):
            return ()
    
    TextWithIndex = DummyNode
    SimpleDynamicTextV1 = DummyNode
    SimpleDynamicText = DummyNode
    SimpleDynamicTextConcat = DummyNode

NODE_CLASS_MAPPINGS = {
    "TextWithIndex": TextWithIndex,
    "SimpleDynamicTextV1": SimpleDynamicTextV1,
    "SimpleDynamicText": SimpleDynamicText,
    "SimpleDynamicTextConcat": SimpleDynamicTextConcat,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TextWithIndex": "📊 带索引文本",
    "SimpleDynamicTextV1": "🎲 简单动态文本 V1",
    "SimpleDynamicText": "🎲 简单动态文本",
    "SimpleDynamicTextConcat": "🔗 简单动态文本连结",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]