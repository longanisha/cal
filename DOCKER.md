# Docker 使用说明

## 构建 Docker 镜像

```bash
docker build -t calculator-app .
```

## 运行 Docker 容器

```bash
docker run -p 8000:8000 calculator-app
```

应用将在 `http://localhost:8000` 运行。

## 使用 Docker Compose（推荐）

项目已包含 `docker-compose.yml` 文件，配置了后端服务和 PostgreSQL 数据库。

### 启动服务

```bash
docker-compose up
```

或者以后台模式运行：

```bash
docker-compose up -d
```

### 停止服务

```bash
docker-compose down
```

### 查看日志

```bash
docker-compose logs -f
```

### 服务配置

- **后端服务**: 运行在 `http://localhost:34242`
- **PostgreSQL 数据库**: 运行在 `localhost:54242`
  - 用户名: `appuser`
  - 密码: `password`
  - 数据库名: `appdb`

## 注意事项

- 数据库数据会持久化保存在 Docker volume `dbdata` 中
- 前端构建产物会在构建时生成并包含在镜像中
- 所有 API 端点都可以通过 `/calculate`, `/history` 等路径访问
- FastAPI 文档可以通过 `http://localhost:34242/docs` 访问
- 如果没有设置 `DATABASE_URL` 环境变量，应用会回退到使用 SQLite（用于本地开发）

