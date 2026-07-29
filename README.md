# 本地知识库RAG智能客服
基于LangChain+Streamlit+Chroma实现的轻量化私有知识库问答系统，支持文件上传入库、多轮带记忆对话、流式输出。
<img width="1299" height="837" alt="image" src="https://github.com/user-attachments/assets/34266c26-de2b-4151-b665-de9d1174c527" />


## 技术栈
1. Web页面：Streamlit
2. LLM/Embedding：阿里DashScope（通义千问qwen-max、text-embedding-v4）
3. 向量数据库：Chroma（本地持久化）
4. RAG框架：LangChain
5. 对话存储：本地JSON文件持久化会话历史

## 文件说明
- app.py：智能客服对话页面，聊天交互、流式AI回答
- app_file_uploader.py：知识库上传页面，上传txt文档向量化入库
- config_data.py：全局配置（向量库路径、切片参数、模型名称等）
- knowledge_base.py：知识库服务，文本切片、MD5去重、写入向量库
- vector_store.py：向量库封装，提供检索器给RAG链路使用
- rag.py：RAG核心链路，检索+prompt+大模型+对话记忆组装
- file_history_store.py：对话历史持久化工具，本地文件存储会话

## 运行说明
1. 配置DashScope环境密钥
2. 启动客服页面：streamlit run app.py
3. 启动知识库上传页面：streamlit run app_file_uploader.py
