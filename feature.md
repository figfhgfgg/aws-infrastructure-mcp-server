# MCP Server 功能規劃 (server.py)

## 目標
建立一個 MCP Server (`server.py`)，讀取 `all_aws_config_exports.json`，並透過六個工具方法將 AWS 資源資訊回傳給 MCP Client。

---

## 資料來源
- 檔案：`all_aws_config_exports.json`
- 格式：AWS Config 匯出的資源清單，每筆資料包含 `resourceType`、`resourceId`、`configuration` 等欄位

---

## 六個方法說明

### 1. `summary`
- **說明**：將整個 `all_aws_config_exports.json` 的原始內容直接回傳給 MCP Client
- **回傳**：完整 JSON 物件

---

### 2. `list-iam`
- **說明**：篩選出 IAM 相關的資源並回傳
- **篩選條件**：`resourceType` 包含 `AWS::IAM::` 的資源（例如 User、Role、Policy、Group）
- **回傳**：JSON Array

---

### 3. `list-network`
- **說明**：篩選出網路相關資源並回傳
- **篩選條件**：`resourceType` 包含以下類型：
  - `AWS::EC2::VPC`
  - `AWS::EC2::Subnet`
  - `AWS::EC2::NetworkInterface`（NIC）
  - `AWS::EC2::SecurityGroup`（SG）
  - `AWS::EC2::NetworkAcl`
  - `AWS::EC2::RouteTable`
  - `AWS::EC2::InternetGateway`
- **回傳**：JSON Array

---

### 4. `list-storage`
- **說明**：篩選出儲存相關資源並回傳
- **篩選條件**：`resourceType` 包含以下類型：
  - `AWS::S3::Bucket`
  - `AWS::EC2::Volume`（EBS）
  - `AWS::EFS::FileSystem`
- **回傳**：JSON Array

---

### 5. `list-compute`
- **說明**：篩選出運算相關資源並回傳
- **篩選條件**：`resourceType` 包含以下類型：
  - `AWS::EC2::Instance`
  - `AWS::Lambda::Function`
  - `AWS::ECS::Cluster`
  - `AWS::ECS::Service`
- **回傳**：JSON Array

---

### 6. `list-all`
- **說明**：整合 IAM、網路、儲存、運算等所有類別，回傳全部資源清單
- **篩選條件**：合併 list-iam + list-network + list-storage + list-compute 的所有資源
- **回傳**：JSON Array（包含所有類別的資源）

---

## 技術架構
- **語言**：Python
- **框架**：`mcp[cli]`
- **資料讀取**：啟動時載入 `all_aws_config_exports.json`，解析每筆 `Results` 內的 JSON 字串
- **依賴套件**：詳見 `requirements.txt`
