md5_path =  "./data/md5.text"

# Chroma
collection_name =  'Shop_info'
persist_directory = './chroma_db'

# spliter
chunk_size = 1000
chunk_overlap = 100
separators = ['。','？','！','.','?','!','……',' ','','\n','\n\n']
max_split_char_number = 1000 # 分割文本的阈值

similarity_threshold = 1    # 检索返回匹配文本数

embedding_model_name = 'text-embedding-v4'
model_name = 'qwen-max'

session_config = {
    "configurable": {
        "session_id": "user_001",
    }
}
