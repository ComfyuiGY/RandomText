# -*- coding: utf-8 -*-
"""
ComfyUI 随机文本插件
"""

import os
import sys
import importlib

current_dir = os.path.dirname(os.path.abspath(__file__))

# 设置 Web 目录
WEB_DIRECTORY = "./web"

try:
    from nodes import (
        TextWithIndex,
        SimpleDynamicTextV1,
        SimpleDynamicText,
        SimpleDynamicTextConcat,
        MultiLineTextIndex,
        TextListSelector,
    )
    print("[RandomText] 使用包导入成功")
    
except ImportError:
    try:
        nodes_dir = os.path.join(current_dir, "nodes")
        
        def load_node(file_name, class_name):
            spec = importlib.util.spec_from_file_location(
                file_name, 
                os.path.join(nodes_dir, f"{file_name}.py")
            )
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return getattr(module, class_name)
        
        TextWithIndex = load_node("text_with_index", "TextWithIndex")
        SimpleDynamicTextV1 = load_node("simple_dynamic_text_v1", "SimpleDynamicTextV1")
        SimpleDynamicText = load_node("simple_dynamic_text", "SimpleDynamicText")
        SimpleDynamicTextConcat = load_node("simple_dynamic_text_concat", "SimpleDynamicTextConcat")
        MultiLineTextIndex = load_node("multi_line_text_index", "MultiLineTextIndex")
        TextListSelector = load_node("text_list_selector", "TextListSelector")
        
        print("[RandomText] 使用手动导入成功")
        
    except Exception as e:
        print(f"[RandomText] 手动导入失败: {e}")
        import traceback
        traceback.print_exc()
        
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
        MultiLineTextIndex = DummyNode
        TextListSelector = DummyNode

NODE_CLASS_MAPPINGS = {
    "TextWithIndex": TextWithIndex,
    "SimpleDynamicTextV1": SimpleDynamicTextV1,
    "SimpleDynamicText": SimpleDynamicText,
    "SimpleDynamicTextConcat": SimpleDynamicTextConcat,
    "MultiLineTextIndex": MultiLineTextIndex,
    "TextListSelector": TextListSelector,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TextWithIndex": "📊 带索引文本",
    "SimpleDynamicTextV1": "🎲 简单动态文本 V1",
    "SimpleDynamicText": "🎲 简单动态文本",
    "SimpleDynamicTextConcat": "🔗 简单动态文本连结",
    "MultiLineTextIndex": "📝 多行文本索引",
    "TextListSelector": "📋 文本列表选择器",
}

print(f"[RandomText] 成功加载 {len(NODE_CLASS_MAPPINGS)} 个节点")

# ========== 注册 API 路由 ==========
try:
    web_api_path = os.path.join(current_dir, "web", "api.py")
    if os.path.exists(web_api_path):
        import importlib.util
        spec = importlib.util.spec_from_file_location("randomtext_api", web_api_path)
        api_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(api_module)
        print("[RandomText] API 路由已注册")
    else:
        print(f"[RandomText] API 文件不存在: {web_api_path}")
except Exception as e:
    print(f"[RandomText] API 路由注册失败: {e}")

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]