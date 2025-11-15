# 快速启动指南

## 第一次运行

### 1. 安装后端依赖
```bash
pip install -r requirements.txt
```

### 2. 安装前端依赖
```bash
npm install
```

### 3. 启动后端服务器（终端1）
```bash
uvicorn main:app --reload
```
后端将在 http://localhost:8000 运行

### 4. 启动前端开发服务器（终端2）
```bash
npm run dev
```
前端将在 http://localhost:3000 运行

### 5. 打开浏览器
访问 http://localhost:3000

## 常用命令

### 后端
- 启动服务器: `uvicorn main:app --reload`
- 查看API文档: http://localhost:8000/docs

### 前端
- 开发模式: `npm run dev`
- 构建生产版本: `npm run build`
- 预览生产版本: `npm run preview`

## 故障排除

### 端口已被占用
- 后端端口8000被占用：修改 `main.py` 或使用 `--port` 参数
- 前端端口3000被占用：修改 `vite.config.js` 中的端口配置

### CORS错误
确保后端已添加CORS中间件（已在 `main.py` 中配置）

### 数据库错误
删除 `database.db` 文件，重新启动后端服务器会自动创建新数据库

## 项目结构说明

- `src/` - React前端源代码
- `main.py` - FastAPI后端主文件
- `models.py` - 数据模型定义
- `database.py` - 数据库配置
- `api.js` - 前端API服务
- `Calculator.jsx` - 计算器组件
- `History.jsx` - 历史记录组件

