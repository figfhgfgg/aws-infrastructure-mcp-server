# ============================================================
# Stage: python:3.11-slim — 精簡映像，適合 ECS Fargate 部署
# ============================================================
FROM python:3.11-slim

# 設定工作目錄
WORKDIR /app

# 先複製 requirements.txt 並安裝套件
# (分層 cache：套件層不因程式碼變動而重 build)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 複製主程式與資料
COPY server.py .
COPY all_aws_config_exports.json .

# 開放 SSE 服務端口
EXPOSE 8000

# 啟動 MCP Server (SSE / uvicorn 模式)
CMD ["python", "server.py"]
