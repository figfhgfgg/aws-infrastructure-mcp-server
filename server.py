import json
import os
from mcp.server.fastmcp import FastMCP

# 初始化 MCP Server
mcp = FastMCP("AWS-Config-Explorer")

# 定義同資料夾底下的 JSON 檔案路徑
JSON_PATH = os.path.join(os.path.dirname(__file__), "all_aws_config_exports.json")

def load_and_parse_data():
    """核心解析方法：讀取 JSON 並將內部字串格式的資源轉換為 Dict 陣列"""
    if not os.path.exists(JSON_PATH):
        return []
        
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    results = data.get("Results", [])
    parsed_items = []
    
    for item in results:
        if isinstance(item, str):
            try:
                parsed_items.append(json.loads(item))
            except json.JSONDecodeError:
                continue
        elif isinstance(item, dict):
            parsed_items.append(item)
            
    return parsed_items

# ① summary (回傳完整原始 JSON)
@mcp.tool()
def summary() -> dict:
    """直接把整個 all_aws_config_exports.json 原始檔案內容傳回給 MCP Client"""
    if not os.path.exists(JSON_PATH):
        return {"error": f"找不到檔案：{JSON_PATH}"}
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

# ② list-iam (IAM 相關資源)
@mcp.tool()
def list_iam() -> list:
    """篩選並以 JSON Array 回傳 IAM 相關資源"""
    items = load_and_parse_data()
    return [
        item for item in items
        if "iam" in str(item.get("resourceType", "")).lower()
        or str(item.get("resourceId", "")).startswith(("role-", "policy-"))
    ]

# ③ list-network (網路資源: VPC, Subnet, NIC, SG, ACL, IGW, RTB)
@mcp.tool()
def list_network() -> list:
    """篩選並以 JSON Array 回傳網路資源"""
    items = load_and_parse_data()
    network_prefixes = ("vpc-", "subnet-", "eni-", "sg-", "acl-", "igw-", "rtb-")
    return [
        item for item in items
        if any(str(item.get("resourceId", "")).startswith(p) for p in network_prefixes)
        or any(k in str(item.get("resourceType", "")).lower() for k in ["vpc", "subnet", "networkinterface", "securitygroup"])
    ]

# ④ list-storage (儲存資源: EBS, S3, EFS)
@mcp.tool()
def list_storage() -> list:
    """篩選並以 JSON Array 回傳與儲存相關的資源"""
    items = load_and_parse_data()
    storage_prefixes = ("vol-", "s3-", "fs-", "config-bucket")
    return [
        item for item in items
        if any(str(item.get("resourceId", "")).startswith(p) for p in storage_prefixes)
        or any(k in str(item.get("resourceType", "")).lower() for k in ["s3", "volume", "efs"])
    ]

# ⑤ list-compute (運算資源: EC2, Lambda, ECS)
@mcp.tool()
def list_compute() -> list:
    """篩選並以 JSON Array 回傳運算資源"""
    items = load_and_parse_data()
    compute_prefixes = ("i-", "lambda-", "ecs-")
    return [
        item for item in items
        if any(str(item.get("resourceId", "")).startswith(p) for p in compute_prefixes)
        or any(k in str(item.get("resourceType", "")).lower() for k in ["instance", "lambda", "ecs"])
    ]

# ⑥ list-all (整合所有類別，回傳全部資源)
@mcp.tool()
def list_all() -> list:
    """整合 IAM、網路、儲存、運算等所有類別，以 JSON Array 回傳全部資源"""
    return (
        list_iam()
        + list_network()
        + list_storage()
        + list_compute()
    )

if __name__ == "__main__":
    import uvicorn
    from starlette.responses import PlainTextResponse
    
    app = mcp.sse_app()
    
    async def health_check(request):
        return PlainTextResponse("OK")
        
    app.add_route("/", health_check)
        
    uvicorn.run(app, host="0.0.0.0", port=8000)