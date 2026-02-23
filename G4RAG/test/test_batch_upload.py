# file: src/test_batch_upload.py

import os
from src.weaviate_engine import WeaviateEngine
from src.embedding import AliyunEmbedding
from src.batch_upload import batch_upload_txt_files

def test_batch_upload():
    print("========== 测试开始 ==========")

    # 配置集合名称（连接信息从 config.yaml 读取）
    class_name = "KGDocument"
    print(f"初始化 WeaviateEngine，集合名称: {class_name}")
    # 从 config.yaml 自动加载配置
    engine = WeaviateEngine(class_name=class_name)

    # 初始化阿里云 Embedding 模型
    print("初始化阿里云 Embedding 模型...")
    embedding_model = AliyunEmbedding(api_key=os.getenv("DASHSCOPE_API_KEY"))

    # 指定存放测试 TXT 文件的目录
    data_dir = os.path.join(os.getcwd(), "data_test")
    print(f"开始批量上传目录：{data_dir} 下的 TXT 文件")

    # 调用批量上传函数
    batch_upload_txt_files(data_dir, engine, embedding_model)

    print("批量上传结束。")
    print("========== 测试结束 ==========")

if __name__ == "__main__":
    test_batch_upload()
