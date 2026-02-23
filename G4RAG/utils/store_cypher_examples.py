import os
import yaml
import weaviate
from weaviate.auth import AuthApiKey
from langchain_weaviate.vectorstores import WeaviateVectorStore
from prompts.prompt_examples import cypher_examples
from src.embedding import AliyunEmbedding

# 从配置文件读取 Weaviate 连接信息
def load_config():
    """加载配置文件"""
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

config = load_config()
weaviate_config = config.get("weaviate", {})

# 连接 Weaviate 客户端
client = weaviate.connect_to_custom(
    http_host=weaviate_config.get("http_host", "localhost"),
    http_port=weaviate_config.get("http_port", 8080),
    http_secure=weaviate_config.get("http_secure", False),
    grpc_host=weaviate_config.get("grpc_host", "localhost"),
    grpc_port=weaviate_config.get("grpc_port", 50051),
    grpc_secure=weaviate_config.get("grpc_secure", False),
    auth_credentials=AuthApiKey(weaviate_config.get("auth_api_key", ""))
)
print("✅ Weaviate 是否就绪：", client.is_ready())

# 初始化 OpenAI 嵌入（你可以替换为自己的 AliyunEmbedding）
embedding_model = AliyunEmbedding(dimensions=1024)

# 初始化 Weaviate VectorStore
vectorstore = WeaviateVectorStore(
    client=client,
    index_name="CypherExamples",
    text_key="text",
    attributes=[],
    embedding=embedding_model
)

# **存入 Weaviate**
texts = [f"Question: {ex['question']}\nCypher: {ex['cypher']}" for ex in cypher_examples]

# 🚀 **按批次存入 Weaviate，确保 batch_size ≤ 10**
BATCH_SIZE = 10
for i in range(0, len(texts), BATCH_SIZE):
    batch = texts[i:i + BATCH_SIZE]
    vectorstore.add_texts(batch)  # 仅传入 batch_size ≤ 10 的数据

client.close()

print("✅ 所有 Cypher 示例已存入 Weaviate！")
