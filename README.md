# 计算器应用

这是一个带有ORM数据库支持的计算器应用，包含React前端和FastAPI后端。

## 功能特性

- 基本的数学计算功能（加、减、乘、除、括号）
- 计算历史记录存储
- 会话管理（10秒间隔自动创建新会话）
- 历史记录查看和删除
- 现代化的React用户界面
- 支持键盘输入

## 项目结构

```
.
├── main.py          # FastAPI后端主文件
├── models.py        # SQLModel数据模型
├── database.py      # 数据库配置
├── schemas.py       # Pydantic模式定义
├── requirements.txt # Python依赖
├── package.json     # Node.js依赖
├── vite.config.js   # Vite配置
├── index.html       # HTML入口文件
├── src/             # React源代码
│   ├── App.jsx      # 主应用组件
│   ├── Calculator.jsx # 计算器组件
│   ├── History.jsx  # 历史记录组件
│   ├── api.js       # API服务
│   ├── main.jsx     # React入口文件
│   └── *.css        # 样式文件
└── README.md        # 项目说明
```

## 安装和运行

### 1. 安装后端依赖

```bash
pip install -r requirements.txt
```

### 2. 安装前端依赖

```bash
npm install
```

或使用 yarn:

```bash
yarn install
```

### 3. 启动后端服务器

在一个终端窗口中运行：

```bash
uvicorn main:app --reload
```

后端服务器将在 `http://localhost:8000` 启动。

### 4. 启动前端开发服务器

在另一个终端窗口中运行：

```bash
npm run dev
```

或使用 yarn:

```bash
yarn dev
```

前端开发服务器将在 `http://localhost:3000` 启动。

### 5. 访问应用

在浏览器中打开 `http://localhost:3000` 即可使用计算器应用。

## API端点

- `POST /calculate` - 计算数学表达式
  - 请求体: `{"expr": "2+2"}`
  - 响应: `{"result": 4, "expr": "2+2"}`

- `GET /history` - 获取所有计算历史
  - 响应: 包含所有计算记录的数组

- `DELETE /history` - 删除所有历史记录
  - 响应: `{"message": "All history deleted"}`

## 数据库

项目使用SQLite数据库，数据库文件 `database.db` 会在首次运行时自动创建。

## 会话管理

系统会自动管理会话：
- 如果两次计算之间的间隔超过10秒，会自动创建新会话
- 每个会话可以包含多个计算记录
- 删除会话时会级联删除相关的计算记录

## 使用说明

1. 在计算器界面输入数学表达式
2. 点击 "=" 按钮或按 Enter 键计算结果
3. 计算历史会自动显示在右侧面板
4. 点击 "清除历史" 按钮可以删除所有历史记录
5. 支持键盘输入和鼠标点击

## 构建生产版本

### 构建前端

```bash
npm run build
```

构建的文件将输出到 `dist/` 目录。

### 预览生产版本

```bash
npm run preview
```

## 技术栈

- **后端**: FastAPI, SQLModel, SQLite
- **前端**: React 18, Vite
- **ORM**: SQLModel (基于SQLAlchemy和Pydantic)
- **样式**: CSS3 (现代响应式设计)

