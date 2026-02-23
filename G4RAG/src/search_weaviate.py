import os
import yaml
import weaviate
from weaviate.auth import AuthApiKey
from weaviate.classes.query import Filter

# 从配置文件读取 Weaviate 连接信息
def load_config():
    """加载配置文件"""
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

config = load_config()
weaviate_config = config.get("weaviate", {})

# 连接 Weaviate
client = weaviate.connect_to_custom(
    http_host=weaviate_config.get("http_host", "localhost"),
    http_port=weaviate_config.get("http_port", 8080),
    http_secure=weaviate_config.get("http_secure", False),
    grpc_host=weaviate_config.get("grpc_host", "localhost"),
    grpc_port=weaviate_config.get("grpc_port", 50051),
    grpc_secure=weaviate_config.get("grpc_secure", False),
    auth_credentials=AuthApiKey(weaviate_config.get("auth_api_key", ""))
)

# 获取 Weaviate Collection
collection = client.collections.get("KGDocument")

# ✅ 统计 nodeType 为 Gene, GO, Pathway, Protein 的数据量
node_types = ["Disease", "Drug", "G4", "Gene", "GO", "Pathway", "Protein"]
counts = {}

for node_type in node_types:
    response = collection.aggregate.over_all(
        filters=Filter.by_property("nodeType").equal(node_type)  # ✅ 过滤 nodeType
    )
    counts[node_type] = response.total_count  # ✅ 获取匹配数据的总数

# ✅ 输出统计结果
print("📊 数据统计结果：")
for node_type, count in counts.items():
    print(f"🔹 {node_type}: {count} 条数据")

# 关闭 Weaviate 连接
client.close()
