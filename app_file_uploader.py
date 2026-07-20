"""
基于streamlit完成web网页上传服务
"""
import time

# streamlit机制：当web页面元素发生变化，则代码重新执行一遍
import streamlit as st
from knowledge_base import KnowledgeBaseService

# 添加网页标题
st.title('文件知识库更新服务')

# file_uploader
uploader_file = st.file_uploader(
    '请上传TXT文件',
    type=['txt'],
    accept_multiple_files=False,  # 仅支持一个文件的上传
)

# session_state就是一个空字典
if "service" not in st.session_state:
    st.session_state['service'] = KnowledgeBaseService()

if uploader_file is not None:
    if uploader_file.type != 'TXT':
        file_name = uploader_file.name   # 获取文件名
        file_size = uploader_file.size/1024   # 获取文件大小（KB）
        file_type = uploader_file.type   # 获取文件类型
        st.subheader(f'文件名为：{file_name}')   # 子标题
        st.write(f'格式为：{file_type}文件，大小为：{file_size:.2f}KB')

        # get_value 获取文件内容 ->bytes ->decode('utf-8)->str
        text = uploader_file.getvalue().decode('utf-8')

        with st.spinner('载入知识库中......'):  #在spinner内执行的代码过程中，会有一个转圈动画
            time.sleep(3)
            result = st.session_state['service'].upload_by_str(text, file_name)
            st.write(result)
