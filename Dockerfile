# 多阶段构建 Dockerfile
# 阶段1: 构建前端
FROM node:18-alpine AS frontend-builder

WORKDIR /app

# 复制前端依赖文件
COPY package.json ./

# 安装前端依赖
RUN npm install

# 复制前端源代码
COPY index.html vite.config.js ./
COPY src ./src

# 构建前端
RUN npm run build

# 阶段2: Python 后端运行时
FROM python:3.11-slim

WORKDIR /app

# psycopg2-binary 是预编译包，不需要编译工具
# 如果需要系统依赖，可以取消下面的注释
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     libpq-dev \
#     && rm -rf /var/lib/apt/lists/*

# 复制后端依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端源代码
COPY main.py database.py models.py schemas.py ./

# 复制 entrypoint 脚本
COPY entrypoint.sh ./

# 设置 entrypoint 脚本执行权限
RUN chmod +x entrypoint.sh

# 从构建阶段复制前端构建产物
COPY --from=frontend-builder /app/dist ./static

# 暴露端口（支持环境变量PORT，默认为5000）
EXPOSE 5000

# 使用 entrypoint 脚本启动
ENTRYPOINT ["./entrypoint.sh"]

