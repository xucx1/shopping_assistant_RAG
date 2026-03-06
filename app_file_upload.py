# -*- coding: utf-8 -*-
"""
@Time    : 2026/3/5,20:34
@Author  : xcx
@File    : app_file_upload.py
@Describe: 基于Streamlit完成web网页上传服务，
        Streamlit的特性：当web页面元素发生变化，整个代码重新执行一遍，因此要借助session_state保存状态
"""
import time

import streamlit as st
from knowledge_base import KnowledgeBaseService

# 添加网页标题
st.title("知识库更新服务")

# 文件上传
uploaded_file = st.file_uploader(
    "请上传txt文件",
    type=["txt"],
    accept_multiple_files=False,    # False表示仅接受一个文件上传
)

# session_state是一个字典
if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if uploaded_file is not None:
    # 提取文件信息
    file_name = uploaded_file.name
    file_type = uploaded_file.type
    file_size = uploaded_file.size / 1024   # kb

    st.subheader(f"文件名：{file_name}")
    st.write(f"格式：{file_type} | 大小：{file_size:.2f} KB")

    # get_value -> bytes -> decode('utf-8)
    text = uploaded_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中..."):
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text, file_name)
        st.write(result)
