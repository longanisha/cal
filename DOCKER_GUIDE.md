# Docker 运行指南

本指南将帮助你使用 Docker 运行这个计算器应用项目。

## 前置要求

- 已安装 Docker Desktop（Mac/Windows）或 Docker Engine（Linux）
- 已安装 Docker Compose（通常包含在 Docker Desktop 中）

## 快速开始

### 方法一：使用 Docker Compose（推荐）

这是最简单的方法，会自动启动后端服务和 PostgreSQL 数据库。

#### 1. 进入项目目录

```bash
cd ex14
```

#### 2. 启动所有服务

```bash
docker-compose up
```

或者以后台模式运行（推荐）：

```bash
docker-compose up -d
```

#### 3. 查看服务状态

```bash
docker-compose ps
```

#### 4. 查看日志

```bash
# 查看所有服务的日志
docker-compose logs -f

# 只查看后端服务的日志
docker-compose logs -f backend

# 只查看数据库服务的日志
docker-compose logs -f database
```

#### 5. 访问应用

- **前端应用**: http://localhost:34242
- **API 文档**: http://localhost:34242/docs
- **测试数据库连接**: http://localhost:34242/test-db
- **根端点**: http://localhost:34242/

#### 6. 停止服务

```bash
# 停止服务但保留数据
docker-compose stop

# 停止服务并删除容器（但保留数据卷）
docker-compose down

# 停止服务并删除所有数据（包括数据库数据）
docker-compose down -v
```

### 方法二：单独使用 Docker

如果你想单独构建和运行容器：

#### 1. 构建镜像

```bash
docker build -t calculator-app .
```

#### 2. 运行数据库容器

```bash
docker run -d \
  --name postgres-db \
  -e POSTGRES_USER=appuser \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=appdb \
  -p 54242:5432 \
  -v dbdata:/var/lib/postgresql/data \
  postgres:16
```

#### 3. 运行应用容器

```bash
docker run -d \
  --name calculator-backend \
  -p 34242:5000 \
  -e DATABASE_URL=postgresql://appuser:password@host.docker.internal:54242/appdb \
  calculator-app
```

**注意**: 如果数据库和应用在同一台机器上，可能需要使用 `host.docker.internal` 或 Docker 网络。

## 服务配置说明

### 端口映射

- **后端服务**: `34242:5000` - 应用运行在容器的 5000 端口，映射到主机的 34242 端口
- **数据库服务**: `54242:5432` - PostgreSQL 运行在容器的 5432 端口，映射到主机的 54242 端口

### 环境变量

- `DATABASE_URL`: PostgreSQL 连接字符串
  - 格式: `postgresql://用户名:密码@主机:端口/数据库名`
  - 在 docker-compose 中自动配置为: `postgresql://appuser:password@database:5432/appdb`

### 数据库配置

- **用户名**: `appuser`
- **密码**: `password`
- **数据库名**: `appdb`
- **数据持久化**: 数据保存在 Docker volume `dbdata` 中

## 常见问题排查

### 1. 端口已被占用

如果端口 34242 或 54242 已被占用，可以修改 `docker-compose.yml` 中的端口映射：

```yaml
ports:
  - "其他端口:5000"  # 修改左侧的端口号
```

### 2. 数据库连接失败

检查数据库容器是否正在运行：

```bash
docker-compose ps
```

查看数据库日志：

```bash
docker-compose logs database
```

### 3. 应用无法启动

查看后端日志：

```bash
docker-compose logs backend
```

### 4. 重新构建镜像

如果修改了代码，需要重新构建：

```bash
docker-compose build
docker-compose up -d
```

或者强制重新构建：

```bash
docker-compose build --no-cache
docker-compose up -d
```

### 5. 清理所有数据重新开始

```bash
# 停止并删除所有容器和数据卷
docker-compose down -v

# 重新启动
docker-compose up -d
```

## 开发模式

如果你在开发过程中需要频繁修改代码，可以使用 volume 挂载：

修改 `docker-compose.yml`，在 `backend` 服务中添加：

```yaml
volumes:
  - ./:/app
  - /app/static  # 排除静态文件目录
```

然后使用开发模式启动：

```bash
docker-compose up
```

## 生产环境建议

1. **修改默认密码**: 在生产环境中，请修改数据库密码
2. **限制 CORS**: 修改 `main.py` 中的 CORS 配置，只允许特定域名
3. **使用环境变量文件**: 创建 `.env` 文件存储敏感信息
4. **启用 HTTPS**: 使用反向代理（如 Nginx）提供 HTTPS
5. **数据库备份**: 定期备份数据库数据

## 有用的 Docker 命令

```bash
# 查看运行中的容器
docker ps

# 查看所有容器（包括已停止的）
docker ps -a

# 进入容器内部
docker exec -it ex14-backend-1 /bin/bash

# 查看容器资源使用情况
docker stats

# 清理未使用的镜像和容器
docker system prune
```

## 测试数据库连接

启动服务后，访问以下端点测试数据库连接：

```bash
curl http://localhost:34242/test-db
```

应该返回：

```json
{
  "db_result": 1,
  "status": "connected"
}
```

## 下一步

- 访问 http://localhost:34242/docs 查看完整的 API 文档
- 使用计算器功能测试应用
- 查看历史记录功能

