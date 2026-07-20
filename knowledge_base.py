"""
向量知识库构建
"""
import os
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

def check_md5(md5_str:str):
    """
    检查传入的md5字符串是否已经被处理
    :return Faslse:md5未处理过
    """
    if not os.path.exists(config.md5_path):
        # if进入表示文件不存在
        open(config.md5_path, 'w',encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path,'r',encoding='utf-8'):
            line = line.strip()  # 处理内容的空格和回车
            if line ==md5_str:
                return True  # 已处理过
        return False

def save_md5(md5_str:str):
    """
    将传入的md5字符串，记录到文件内
    """
    with open(config.md5_path,'a',encoding='utf-8') as f:
        f.write(md5_str+'\n')


def get_string_md5(input_str:str,encoding='utf-8'):
    """
    将传入的字符串转换为md5字符串
    :return:
    """

    # 将字符串转换为bytes字节数据
    str_encode = input_str.encode(encoding=encoding)
    # 创建md5对象
    md5_obj = hashlib.md5()  # 得到md5对象
    md5_obj.update(str_encode)   # 更新内容（传入即将要转换的字节数组）
    md5_str = md5_obj.hexdigest() # 得到md5的十六进制字符串
    return md5_str


class KnowledgeBaseService(object):
    def __init__(self):
        os.makedirs(config.persist_directory,exist_ok=True) # 如果文件夹不存在则创建

        self.chroma = Chroma(    # 向量存储的实例
            collection_name=config.collection_name,# 数据库的表名
            embedding_function=DashScopeEmbeddings(model='text-embedding-v4'),   # 嵌入模型
            persist_directory=config.persist_directory  # 数据库本地存储文件夹
        )
        self.spliter = RecursiveCharacterTextSplitter(   # 文本分割器的对象
            chunk_size=config.chunk_size, # 分割后的文本段最大长度
            chunk_overlap=config.chunk_overlap , # 连续文本段的字符串重叠数量
            separators=config.separators ,  # 自然段落的划分符号
            length_function=len
        )

    def upload_by_str(self,data,filename):
        """
        将传入的字符串进行向量化，存入向量库中
        :param data: 传入的字符串
        :param filename:  向量库名称
        :return:
        """
        md5_hex = get_string_md5(data)
        if check_md5(md5_hex):
            return '跳过，内容已存在知识库中'
        if len(data)>config.max_split_char_number:
            knowledge_chunks = self.spliter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            'source': filename,
            'create_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "operator":'小李',

        }
        self.chroma.add_texts(    # 内容加载到向量库中
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks]
        )

        save_md5(md5_hex)
        return '内容已成功存入数据库'





if __name__ == '__main__':
    knowledge_base = KnowledgeBaseService()
    r = knowledge_base.upload_by_str('张杰','textfile')
    print(r)