#!/bin/bash
# ============================================================
# MCP Server - AWS CloudShell 一鍵安裝啟動腳本
# 使用方式：在 CloudShell 上傳 mcpproject.zip 後執行此腳本
# ============================================================

set -e  # 任何指令失敗即停止

echo "=========================================="
echo "  MCP Server CloudShell 部署腳本"
echo "=========================================="

# --- 1. 解壓縮 ---
echo "[1/4] 解壓縮 mcpproject.zip..."
unzip -o ~/mcpproject.zip -d ~/mcpproject
cd ~/mcpproject
echo "      ✓ 解壓完成，檔案列表："
ls -lh

# --- 2. 建立虛擬環境 ---
echo "[2/4] 建立 Python 虛擬環境..."
python3 -m venv .venv
source .venv/bin/activate
echo "      ✓ 虛擬環境啟動：$(python --version)"

# --- 3. 安裝依賴 ---
echo "[3/4] 安裝 Python 套件..."
pip install --upgrade pip -q
pip install -r requirements.txt -q
echo "      ✓ 套件安裝完成"
pip show mcp | grep -E "^(Name|Version):"

# --- 4. 驗證並啟動 ---
echo "[4/4] 驗證 server.py 語法..."
python -m py_compile server.py
echo "      ✓ 語法正確"

echo ""
echo "=========================================="
echo "  ✅ 部署完成！正在啟動 MCP Server..."
echo "  (使用 Ctrl+C 可停止)"
echo "=========================================="
echo ""

python server.py
