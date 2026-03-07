# -*- coding: utf-8 -*-
"""
@Time    : 2026/3/5,21:15
@Author  : xcx
@File    : config_data.py
@Describe: 配置文件
"""

md5_path = "./md5.txt"

# Chroma
collection_name = "rag"
persist_directory = "./chroma_db"

# spliter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "?", "!", "。", "？", "！", " ", ""]
max_split_char_number = 1000    # 文本分割的阈值

#
similarity_threshold = 2        # 检索返回的匹配文档数量

embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"

session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }