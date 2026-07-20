import json
import os
from typing import Sequence
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict
from langchain_core.runnables import RunnableWithMessageHistory

def get_history(session_id):
    return FileChatMessageHistory(session_id, './chat_history')
class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self,session_id,storage_path):
        self.session_id = session_id  # 会话ID
        self.storage_path = storage_path # 不同ID会话文件的存储位置
        # 完整的文件路径
        self.file_path = os.path.join(self.storage_path,self.session_id)
        # 确保文件路径存在
        os.makedirs(os.path.dirname(self.file_path),exist_ok=True)

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        # Sequence :序列 类似list
        all_message = list(self.messages) # 已有的消息列表
        all_message.extend(messages)    # 新的和已有的消息列表融合为一个list

        # 将数据同步写入到本地文件中
        # 类对象写入文件 -> 一堆二进制
        # 为了方便，可以将BaseMessage消息转为字典（借助json模块以json字符串写入文件）
        # 官方message_to_dict:单个消息转换为字典
        new_messages = []
        for message in all_message:
            d = message_to_dict(message)
            new_messages.append(d)

        # 将数据写入文件
        with open(self.file_path,'w') as f:
            json.dump(new_messages,f)

    @property   # 装饰器将messages方法变成成员属性使用
    def messages(self) -> list[BaseMessage]:
        # 当前文件内：list[字典]
            try:
                with open(self.file_path,'r') as f:
                    messsages_data = json.load(f)   # 返回值是：list[字典]
                    return messages_from_dict(messsages_data)
            except FileNotFoundError:
                return []


    def clear(self)->None:
        with open(self.file_path,'w') as f:
            json.dump([],f)


def get_history(session_id):
    return FileChatMessageHistory(session_id, '../chat_history')
