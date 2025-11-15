#!/bin/bash

# 启动后端服务器
echo "启动后端服务器..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000

