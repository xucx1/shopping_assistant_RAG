# -*- coding: utf-8 -*-
"""
@Time    : 2026/3/7,19:44
@Author  : xcx
@File    : app_qa.py
@Describe: 
"""
import time
import config_data as config
import streamlit as st
from rag import RagService

def capture(generator, cache_list):
    for chunk in generator:
        cache_list.append(chunk)
        yield chunk

st.title("智能客服")
st.divider()        # 分隔符

if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "你好，有什么可以帮助你？"}]

if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()

for message in st.session_state["messages"]:
    st.chat_message(message["role"]).write(message["content"])
# 在页面最下方提供用户输入栏
prompt = st.chat_input()

if prompt:
    # 在页面输出用户的提问
    st.chat_message("user").write(prompt)
    st.session_state["messages"].append({"role": "user", "content": prompt})

    ai_answer_list = []
    with st.spinner("AI思考中..."):
        # 使用stream方法，返回的结果是一个迭代器
        ai_answer = st.session_state["rag"].chain.stream({"input": prompt}, config.session_config)
        # 这一步输出完后，迭代器中的内容为空
        # st.chat_message("assistant").write_stream(ai_answer)
        # 因此用自定义函数将每一次的回答都存到一个列表里
        st.chat_message("assistant").write_stream(capture(ai_answer, ai_answer_list))

        st.session_state["messages"].append({"role": "assistant", "content": "".join(ai_answer_list)})
