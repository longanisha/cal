from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlmodel import Session, select, create_engine, text
from datetime import datetime
from typing import List
import re
import os

from database import get_session, create_db_and_tables
from models import CalculatorLog, Session as SessionModel
from schemas import Expression

# Get DATABASE_URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL")

# Create engine if DATABASE_URL is provided
if DATABASE_URL:
    # Convert postgresql:// to postgresql+psycopg2:// for SQLAlchemy if needed
    if DATABASE_URL.startswith("postgresql://") and "psycopg2" not in DATABASE_URL:
        DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg2://", 1)
    engine = create_engine(DATABASE_URL, echo=True)
else:
    engine = None

app = FastAPI()

# 挂载静态文件（用于生产环境）
static_dir = "static"
if os.path.exists(static_dir):
    # 挂载 assets 目录到 /assets 路径
    assets_dir = os.path.join(static_dir, "assets")
    if os.path.exists(assets_dir):
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")
    
    # 挂载其他静态资源（如 vite.svg）
    app.mount("/static", StaticFiles(directory=static_dir), name="static")
    
    @app.get("/")
    async def read_root():
        """Serve the React app index.html"""
        return FileResponse(os.path.join(static_dir, "index.html"))
else:
    @app.get("/")
    def read_root():
        """Root endpoint when static files are not available"""
        return {"message": "FastAPI + Postgresql running!"}

# 添加CORS中间件以支持前端连接
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该指定具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    """Create database tables on startup with retry logic"""
    import time
    max_retries = 10
    retry_delay = 2
    
    for attempt in range(max_retries):
        try:
            create_db_and_tables()
            break
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Database connection failed (attempt {attempt + 1}/{max_retries}): {e}")
                print(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                print(f"Failed to connect to database after {max_retries} attempts: {e}")
                raise


@app.get("/test-db")
def test_db():
    """Test database connection"""
    if not engine:
        return {"error": "DATABASE_URL not configured"}
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            return {"db_result": result.one()[0], "status": "connected"}
    except Exception as e:
        return {"error": str(e), "status": "connection failed"}


def evaluate_expression(expr: str) -> float:
    """Evaluate a mathematical expression safely"""
    # Remove whitespace
    expr = expr.replace(" ", "")
    
    # Basic validation - only allow numbers, operators, and parentheses
    if not re.match(r'^[0-9+\-*/().\s]+$', expr):
        raise ValueError("Invalid expression")
    
    try:
        result = eval(expr)
        return float(result)
    except Exception as e:
        raise ValueError(f"Error evaluating expression: {str(e)}")


@app.post("/calculate")
def calculate(expression: Expression, db: Session = Depends(get_session)):
    """
    Calculate expression and store in database.
    Creates a new session if more than 10 seconds have passed since last calculation.
    """
    # Evaluate the expression
    try:
        result = evaluate_expression(expression.expr)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    current_time = datetime.now()
    
    # Get the latest log to check timestamp (as suggested in requirements)
    log_statement = select(CalculatorLog).order_by(CalculatorLog.timestamp.desc())
    latest_log = db.exec(log_statement).first()
    
    # Get the latest session (to check if we need to end it)
    session_statement = select(SessionModel).order_by(SessionModel.started_at.desc())
    latest_session = db.exec(session_statement).first()
    
    # Check if the latest session is active (not ended)
    active_session = latest_session if (latest_session and latest_session.ended_at is None) else None
    
    # Determine if we need a new session
    need_new_session = False
    
    if latest_log is None:
        # No logs exist - create session if none exists
        if active_session is None:
            need_new_session = True
    else:
        # Check if more than 10 seconds have passed since the latest log
        time_diff = current_time - latest_log.timestamp
        if time_diff.total_seconds() > 10:
            # More than 10 seconds passed - end current session and create new one
            if active_session is not None:
                active_session.ended_at = current_time
                db.add(active_session)
                db.commit()
            need_new_session = True
    
    # Create new session if needed, otherwise use existing active session
    if need_new_session:
        new_session = SessionModel(
            name=f"Session {current_time.strftime('%Y%m%d_%H%M%S')}",
            started_at=current_time,
            ended_at=None
        )
        db.add(new_session)
        db.commit()
        db.refresh(new_session)
        session_id = new_session.id
    else:
        # Ensure we have an active session (fallback if somehow we don't have one)
        if active_session is None:
            new_session = SessionModel(
                name=f"Session {current_time.strftime('%Y%m%d_%H%M%S')}",
                started_at=current_time,
                ended_at=None
            )
            db.add(new_session)
            db.commit()
            db.refresh(new_session)
            session_id = new_session.id
        else:
            session_id = active_session.id
    
    # Create new log entry
    log_entry = CalculatorLog(
        expr=expression.expr,
        result=result,
        timestamp=current_time,
        session_id=session_id
    )
    db.add(log_entry)
    db.commit()
    db.refresh(log_entry)
    
    return {"result": result, "expr": expression.expr}


@app.get("/history", response_model=List[dict])
def get_history(db: Session = Depends(get_session)):
    """Retrieve all calculation logs from the database"""
    statement = select(CalculatorLog).order_by(CalculatorLog.timestamp.desc())
    logs = db.exec(statement).all()
    
    return [
        {
            "id": log.id,
            "expr": log.expr,
            "result": log.result,
            "timestamp": log.timestamp.isoformat(),
            "session_id": log.session_id
        }
        for log in logs
    ]


@app.delete("/history")
def delete_history(db: Session = Depends(get_session)):
    """Delete all sessions (which will cascade to calculator logs)"""
    # Delete all sessions - cascade delete will automatically delete related logs
    statement = select(SessionModel)
    sessions = db.exec(statement).all()
    
    for session in sessions:
        db.delete(session)
    
    db.commit()
    
    return {"message": "All history deleted"}


# Catch-all route for frontend routing (must be last)
if os.path.exists(static_dir):
    @app.get("/{full_path:path}")
    async def serve_frontend(full_path: str):
        """Serve the React app for all non-API routes"""
        # Don't serve index.html for API routes, static files, or assets
        if full_path.startswith(("api/", "static/", "assets/", "docs", "openapi.json", "calculate", "history", "test-db")):
            raise HTTPException(status_code=404, detail="Not found")
        return FileResponse(os.path.join(static_dir, "index.html"))

