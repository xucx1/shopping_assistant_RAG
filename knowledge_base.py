# -*- coding: utf-8 -*-
"""
@Time    : 2026/3/5,21:05
@Author  : xcx
@File    : knowledge_base.py
@Describe: 知识库
"""
import os
import config_data as config
import hashlib

def check_md5(md5_str : str):
    """检查传入的md5字符串是否已经被处理过了
        :return False md5未处理过
        :return True md5处理过，已有记录
    """
    if not os.path.exists(config.md5_path):
        # 如果文件不存在，则创建，并返回False
        open(config.md5_path, 'w', encoding="utf-8").close()
        return False
    else:
        # 文件存在，读文件 .readlines() 的作用是一次性读取文件的所有内容，并将每一行作为一个字符串存入一个列表中。
        for line in open(config.md5_path, 'r', encoding="utf-8").readlines():
            line = line.strip() # 去掉字符串前后的空格和回车
            if line == md5_str:
                return True     # 已处理过

        return False

def save_md5(md5_str : str):
    """将传入的md5字符串，记录到文件内保存"""
    with open(config.md5_path, 'a', encoding="utf-8") as f:
        f.write(md5_str + '\n')

def get_string_md5(input_str : str, encoding='utf-8'):
    """将传入的字符串转换为md5字符串"""

    # 将字符串转换为bytes字节数组
    str_bytes = input_str.encode(encoding)
    # 创建md5对象
    md5_obj = hashlib.md5()     # 得到md5对象
    md5_obj.update(str_bytes)   # 更新内容（传入即将要转换的字节数组）
    return md5_obj.hexdigest()  # 返回md5的十六进制字符串

class KnowledgeBaseService(object):
    def __init__(self):
        self.chroma = None      # 向量存储的实例 Chroma向量库对象
        self.spliter = None     # 文本分割器的对象

    def upload_by_str(self, data, filename):
        """将传入的字符串，进行向量化，存入向量数据库中"""
        pass


if __name__ == '__main__':
    pass
